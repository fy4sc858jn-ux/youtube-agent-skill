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

`videos/neujahr-2027/`: «1 Ball vs 2026» (29 с, 60 к/с) для Mega Test Boom: удары играют «Auld Lang Syne», на 1 ❤️ время замирает, из шариков собирается «2027». Физика в `sim.py`, картинка в `bild.py`, звук в `ton.py`, начало с перемоткой и обложка в `film.py`, тексты для YouTube в `youtube.md`. Сборка: `bash videos/neujahr-2027/build.sh`.

`videos/kolben-3d/`: «Kann der Kolben ALLES zerdrücken?» (24 с): реалистичный 3D-ролик, поршень давит гнома, лёд, резиновую утку и алмаз, на алмазе мотор взрывается. Сборка: `bash videos/kolben-3d/build.sh`.

`videos/ente-16384/`: «Warte bis 16.384» (18 с): шарик удваивается до 16 384, и шарики складываются в картинку: утка в тёмных очках за рулём. Сборка: `bash videos/ente-16384/build.sh`.

`videos/schwarzes-loch/`: «DON'T FEED IT!» (22 с, 60 к/с) для Mega Test Boom: чёрная дыра съедает 1 шарик и выплёвывает 2, после 10 000 схлопывается, тишина и взрыв. Физика в `sim.py`, картинка, начало и обложка в `bild.py`, звук в `ton.py`, тексты для YouTube в `youtube.md`. Сборка: `bash videos/schwarzes-loch/build.sh`.

`videos/boss-lacht/`: «HE LAUGHS = ×2» (25 с, 60 к/с) для Mega Test Boom: босс боится щекотки, каждый его смех удваивает шарики; на 1 ❤️ он плачет, после взрыва боссов становится двое. Физика в `sim.py`, лицо, картинка, начало и обложка в `bild.py`, голоса и звук в `ton.py`, тексты для YouTube в `youtube.md`. Сборка: `bash videos/boss-lacht/build.sh`.

`videos/zahnrad/`: «1 Ball vs GEAR» (21 с, 60 к/с) для Mega Test Boom: внутри круга крутится полая шестерня с зубьями снаружи и внутри, шарик между зубьями делится на 2, одна половина пролетает на другую сторону; на 4096 её клинит, и круг лопается. Физика в `sim.py`, картинка, начало и обложка в `bild.py`, звук в `ton.py`, тексты для YouTube в `youtube.md`. Сборка: `bash videos/zahnrad/build.sh`.

`videos/smileys/`: «Pick Your Smiley» (21 с, 60 к/с) для Mega Test Boom: 5 смайликов сталкиваются, каждый удар ×2, на 2000 круг лопается, потом победитель. Физика в `sim.py`, смайлики, начало и обложка в `bild.py`, собственная музыка в `ton.py`, тексты для YouTube в `youtube.md`. Сборка: `bash videos/smileys/build.sh`.

`videos/farbenkrieg/`: «Color War» (27 с, 60 к/с) для Mega Test Boom: шарики 4 цветов отбирают друг у друга поле, слабый цвет получает RAGE MODE, жёлтый поднимается с 6% до 100%. Физика в `sim.py`, картинка, начало и обложка в `bild.py`, собственная музыка в `ton.py`, тексты для YouTube в `youtube.md`. Сборка: `bash videos/farbenkrieg/build.sh`.

`videos/oma-rs6/`: «Oma mit 300 km/h zur Tankstelle» (32 с, на немецком) для Oma Turbo: новогодняя ночь, бак пуст, бабушка на RS6 обгоняет всех на автобане. Машины и физика езды в 3D (three.js): `autos.js`, `film.js`; герои, надписи и обложка в `szenen.js`, звук в `audio.py`, тексты для YouTube в `youtube.md`. Сборка: `bash videos/oma-rs6/build.sh` (после сборки первой серии).

`videos/oma-rs6-real/`: та же история с реалистичными машинами (60 с, на немецком) для Oma Turbo: дорога, машины и заправка отрендерены в Blender (Cycles), бабушка и огурец остались мультяшными. План поездки в `fahrt.py`, сцены в `szene.py`, герои и надписи в `ebene.js`, звук в `audio.py`, тексты для YouTube в `youtube.md`, источники моделей в `modelle/QUELLEN.md`. Сборка: `PY=<python с bpy> bash videos/oma-rs6-real/build.sh` (около 4 часов на 4 ядрах).
