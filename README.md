# youtube-agent-skill

- `skills/`, `examples/`, `.claude-plugin/`: двенадцать навыков `yt-*` для Claude. Автор [pedrambuilds](https://github.com/pedrambuilds/youtube-agent-skill), лицензия MIT (см. `LICENSE`), копия без изменений.
- `videos/oma-turbo/`: мультик «Oma-Turbo» (на немецком, 41 с, 1080×1920) и его исходники.

## Установить навыки

```bash
mkdir -p ~/.claude/skills && cp -R skills/yt-* ~/.claude/skills/
```

## Собрать мультик заново

```bash
bash videos/oma-turbo/build.sh
```

Нужны Python 3, Node.js с Playwright, ffmpeg и шрифт Inter. Голоса (Piper, записи CC0) скачиваются при первом запуске.
Реплики в `lines.txt`, рисунок и сцены в `toon.js`, звук и тайминг в `audio.py`.

## Серия 2: Silvester

`videos/oma-silvester/`: «Oma verschläft Silvester» (48 с), сценарий в `script.md`, сцены в `ep2.js`. Герои берутся из первой серии, поэтому сначала один раз запустите её сборку:

```bash
bash videos/oma-turbo/build.sh && bash videos/oma-silvester/build.sh
```

## Обложки

`videos/covers/`: обложки обеих серий, 1080×1920 и 1280×720. Перерисовать: `node videos/covers/covers.js`.

## Серия 3: Воскресенье

`videos/oma-sonntag/`: «Ein Nagel am Sonntag» (24 с), сцены в `ep3.js`. Сборка: `bash videos/oma-sonntag/build.sh` (после сборки первой серии).

## Серия 4: Трактор

`videos/oma-traktor/`: «Oma auf dem Traktor» (25 с), сцены в `ep4.js`. Сборка: `bash videos/oma-traktor/build.sh` (после сборки первой серии).

`videos/oma-parken/`: «Oma parkt ein» (26 с), сцены в `ep5.js`. Сборка: `bash videos/oma-parken/build.sh` (после сборки первой серии).

## Реалистичные 3D-ролики

`videos/rennen-3d/`: «1000 PS gegen Spielzeugauto» (18 с), Blender Cycles. Сцена в `scene2.py` и `strasse.py`, дым в `rauch.py`, монтаж в `zusammen.py`, сборка: `videos/rennen-3d/build.sh`. Авторы моделей: `CREDITS.md` (указать в описании видео).

`videos/traktor-3d/`: «1000 PS vs. Oma» (20 с): спорткар застрял в грязи, бабушка вытаскивает его трактором. Лицензии моделей: `videos/traktor-3d/CREDITS.md`. Сборка: `bash videos/traktor-3d/build.sh`.

## Physik-Shorts

`videos/turbo-kugeln/`: «Jeder Treffer = mehr PS» (26 с, 60 к/с): шарики, турбина и взрыв при 3000. Физика в `sim.py`, картинка в `bild.py`, звук в `ton.py`. Сборка: `bash videos/turbo-kugeln/build.sh`.

`videos/diesel-benzin/`: «Diesel oder Benzin?» (23,8 с): два цвета борются за круг. `videos/sechs-gaenge/`: «1 Kugel gegen 6 Gänge» (25,2 с): шарики пробивают шесть колец. Общий код в `videos/physik-kern/kern.py`. Сборка: `bash videos/physik-kern/build.sh diesel-benzin` (или `sechs-gaenge`).

`videos/quad-turbo/`: новая версия turbo-kugeln (26,4 с): одна турбина, потом Bi-Turbo и Quad-Turbo, лимит 5000. Сборка: `bash videos/physik-kern/build.sh quad-turbo`.

`videos/kolben/`: «Wie lange hält der Zylinder?» (26 с): поршень давит стеклянные шарики в гильзе, каждый ход ×2, на 2048 цилиндр лопается. Сборка: `bash videos/physik-kern/build.sh kolben`.

<<<<<<< Updated upstream
`videos/kolben-3d/`: «Kann der Kolben ALLES zerdrücken?» (24 с): реалистичный 3D-ролик, поршень давит гнома, лёд, резиновую утку и алмаз, на алмазе мотор взрывается. Сборка: `bash videos/kolben-3d/build.sh`.

`videos/ente-16384/`: «Warte bis 16.384» (18 с): шарик удваивается до 16 384, и шарики складываются в картинку: утка в тёмных очках за рулём. Сборка: `bash videos/ente-16384/build.sh`.
=======
## Клипы через Runway

`videos/runway/klip.py`: короткий клип из текста или картинки через Runway API. Без `--start` только показывает цену, с `--start` тратит кредиты. Ключ хранится в переменной `RUNWAYML_API_SECRET`, не в репозитории.

```bash
pip install -r videos/runway/requirements.txt
python3 videos/runway/klip.py "Oma faehrt Traktor im Schnee" --start --aus oma.mp4
```
>>>>>>> Stashed changes
