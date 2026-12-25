"""Holt die Clips von Runway. Kostet Credits, darum nur auf Zuruf:
  python clips.py          zeigt nur den Plan, kostet nichts
  python clips.py s1       erzeugt einen Clip (clips/s1.mp4)
  python clips.py alle     erzeugt alle, die noch fehlen
Neu wuerfeln: clips/s1.mp4 loeschen und noch einmal starten.
Der Schluessel kommt aus der Umgebungsvariable RUNWAYML_API_SECRET."""
import os, sys, time, urllib.request
from pathlib import Path

MODEL, RATIO = 'veo3.1_fast', '1080:1920'
OUT = Path(__file__).parent / 'clips'
WELT = ('Photorealistic cinematic vertical video, snowy Bavarian village, steep icy street, half-timbered houses, '
        'overcast winter daylight, light snowfall. ')
AUTO = 'a low glossy red supercar without any logos, dark tinted windows'
OMA = ('a small sturdy grandmother of about 80, seen with a long purple wool coat, white bun, round glasses, '
       'thick yellow knitted scarf covering her mouth, pushing a silver four-wheeled rollator walker')
NEG = 'text, captions, subtitles, logos, watermark, license plate text, extra people, cartoon, deformed hands'
SZENEN = {
    's1': (6, WELT + f'Low camera at the bottom of the hill behind {AUTO}. It tries to drive uphill, the rear wheels spin wildly '
              'on the ice and spray snow toward the camera, the car wiggles left and right but gains no ground.'),
    's2': (4, WELT + f'Side tracking shot. {OMA}, walks calmly and steadily uphill from left to right, '
              f'overtaking {AUTO} that is stuck on the ice with spinning wheels.'),
    's3': (6, WELT + 'Starts as an extreme close-up at ground level of the small rollator wheels wrapped in tiny steel snow chains, '
              f'gripping the ice. The camera rises and shows {OMA}, walking away uphill, while in the background '
              f'{AUTO} slowly slides backwards down the hill.'),
}


def hole(client, name):
    ziel, merk = OUT / f'{name}.mp4', OUT / f'{name}.task'
    if ziel.exists():
        return print(name, 'ist schon da')
    if not merk.exists():
        dauer, prompt = SZENEN[name]
        # Ohne automatische Wiederholung, damit kein Clip doppelt bezahlt wird.
        task = client.with_options(max_retries=0).text_to_video.create(
            model=MODEL, ratio=RATIO, duration=dauer, prompt_text=prompt, negative_prompt=NEG, audio=False)
        merk.write_text(task.id)  # nach einem Abbruch geht es mit demselben Auftrag weiter
        print(name, 'gestartet, hoechstens', task.estimated_cost.credits, 'Credits', flush=True)
    ende = time.time() + 1800
    while (t := client.tasks.retrieve(merk.read_text())).status not in ('SUCCEEDED', 'FAILED', 'CANCELLED'):
        if time.time() > ende:
            sys.exit(f'{name}: dauert zu lange, spaeter noch einmal starten')
        time.sleep(6)
    if t.status != 'SUCCEEDED':
        merk.unlink()
        sys.exit(f"{name}: {t.status} {getattr(t, 'failure', '')}")
    teil = ziel.with_suffix('.teil')
    urllib.request.urlretrieve(t.output[0], teil)
    teil.rename(ziel)
    merk.unlink()
    print(name, 'fertig:', ziel)


def main():
    wahl = sys.argv[1:]
    if not wahl:
        for n, (d, p) in SZENEN.items():
            print(f'{n}: {MODEL}, {RATIO}, {d} s, {len(p)} Zeichen\n  {p}\n')
        return
    if wahl == ['alle']:
        wahl = list(SZENEN)
    if falsch := [n for n in wahl if n not in SZENEN]:
        sys.exit(f'Unbekannt: {falsch}. Es gibt: {list(SZENEN)} oder alle')
    if not os.environ.get('RUNWAYML_API_SECRET'):
        sys.exit('RUNWAYML_API_SECRET fehlt')
    from runwayml import RunwayML
    OUT.mkdir(exist_ok=True)
    client = RunwayML()
    for n in wahl:
        hole(client, n)


if __name__ == '__main__':
    main()
