"""Короткий клип через Runway API: из текста или из картинки (первый кадр).

  python3 klip.py "Oma faehrt Traktor im Schnee"                  # только цена
  python3 klip.py "Oma faehrt Traktor im Schnee" --start          # создать, тратит кредиты
  python3 klip.py "Kamera faehrt langsam heran" --bild oma.png --modell gen4_turbo --start
  python3 klip.py --task <id>                                     # забрать готовый клип

Ключ берётся из переменной RUNWAYML_API_SECRET.
"""
import argparse
import os
import sys
from pathlib import Path

# Кредиты за секунду по каталогу Runway на 27.12.2026, цены могут измениться.
MODELLE = {
    "gen4.5": dict(preis=12, sek=range(2, 11), ratio={"hoch": "720:1280", "quer": "1280:720"}),
    "gen4_turbo": dict(preis=5, sek=range(2, 11), ratio={"hoch": "720:1280", "quer": "1280:720"}, nur_bild=True),
    "veo3.1_fast": dict(preis=10, preis_ton=15, sek=(4, 6, 8), ratio={"hoch": "1080:1920", "quer": "1920:1080"}),
}


def argumente(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("text", nargs="?", help="описание клипа, до 1000 знаков")
    p.add_argument("--bild", type=Path, help="первый кадр: png, jpg или webp")
    p.add_argument("--modell", choices=MODELLE, default="gen4.5")
    p.add_argument("--sek", type=int, default=4)
    p.add_argument("--format", choices=("hoch", "quer"), default="hoch")
    p.add_argument("--ton", action="store_true", help="со звуком (только veo3.1_fast)")
    p.add_argument("--aus", type=Path, default=Path("klip.mp4"), help="куда сохранить")
    p.add_argument("--start", action="store_true", help="создать клип (тратит кредиты)")
    p.add_argument("--task", help="не создавать, а дождаться готовой задачи и скачать")
    a = p.parse_args(argv)
    if a.aus.exists():
        p.error(f"{a.aus} уже есть, укажите другое имя в --aus")
    if a.task:
        return a
    m = MODELLE[a.modell]
    if not a.text:
        p.error("нужен текст")
    if len(a.text.encode("utf-16-le")) // 2 > 1000:
        p.error("текст длиннее 1000 знаков")
    if a.sek not in m["sek"]:
        p.error(f"{a.modell}: --sek может быть {', '.join(map(str, m['sek']))}")
    if m.get("nur_bild") and not a.bild:
        p.error(f"{a.modell} работает только с --bild")
    if a.ton and "preis_ton" not in m:
        p.error(f"{a.modell} не умеет звук")
    if a.bild and not a.bild.is_file():
        p.error(f"нет файла {a.bild}")
    return a


def kosten(a):
    m = MODELLE[a.modell]
    return a.sek * (m["preis_ton"] if a.ton else m["preis"])


def erstellen(client, a):
    """Отправляет ровно одну задачу и возвращает её."""
    felder = dict(model=a.modell, prompt_text=a.text, duration=a.sek, ratio=MODELLE[a.modell]["ratio"][a.format])
    if "preis_ton" in MODELLE[a.modell]:
        felder["audio"] = a.ton  # явно: звук меняет цену
    if a.bild:
        uri = client.uploads.create_ephemeral(file=a.bild).uri
        return client.image_to_video.create(prompt_image=uri, **felder)
    return client.text_to_video.create(**felder)


def laden(url, ziel):
    """Ссылка на результат временная, поэтому сразу сохраняем файл."""
    import httpx

    ziel.parent.mkdir(parents=True, exist_ok=True)
    teil = ziel.with_name(ziel.name + ".part")
    with httpx.stream("GET", url, follow_redirects=True, timeout=120) as r:
        r.raise_for_status()
        with teil.open("wb") as f:
            for stueck in r.iter_bytes():
                f.write(stueck)
    teil.replace(ziel)


def main(argv=None):
    a = argumente(argv)
    if not a.task:
        print(f"{a.modell}, {a.sek} с, {MODELLE[a.modell]['ratio'][a.format]}: примерно {kosten(a)} кредитов")
        if not a.start:
            print("Ничего не создано. Для запуска добавьте --start.")
            return 0
    if not os.environ.get("RUNWAYML_API_SECRET"):
        print("Нет ключа: задайте переменную RUNWAYML_API_SECRET.", file=sys.stderr)
        return 1

    import runwayml

    # Без автоповтора: повторный запрос мог бы создать и оплатить второй клип.
    client = runwayml.RunwayML(max_retries=0)
    try:
        if a.task:
            task = client.tasks.retrieve(a.task)
        else:
            task = erstellen(client, a)
            print(f"Задача {task.id}, жду результат...", flush=True)
        fertig = task.wait_for_task_output()
    except runwayml.TaskFailedError as e:
        d = e.task_details
        print(f"Не получилось: {getattr(d, 'failure', d.status)} ({getattr(d, 'failure_code', None)})", file=sys.stderr)
        return 1
    except runwayml.TaskTimeoutError as e:
        print(f"Ещё не готово. Забрать позже: klip.py --task {e.task_details.id}", file=sys.stderr)
        return 1
    except runwayml.APIError as e:
        print(f"Ошибка Runway: {e}", file=sys.stderr)
        if not a.task and "task" in locals():
            print(f"Задача уже создана. Забрать: klip.py --task {task.id}", file=sys.stderr)
        return 1

    try:
        laden(fertig.output[0], a.aus)
    except Exception as e:
        print(f"Клип готов, но не скачался: {e}\nПовторить: klip.py --task {fertig.id}", file=sys.stderr)
        return 1
    print(f"Готово: {a.aus}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
