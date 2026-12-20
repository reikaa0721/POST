# POST / 2050 · Prism

[Watch the film or the one-minute spot](https://post-prism-2050.vercel.app/) · [Original edition](https://post-2050-isle.vercel.app/)

![POST by Isle Systems](poster.jpg)

A field recording travels from a personal archive to a public performance. The user selects a wave photograph and a recording. POST samples the image, sets a tempo and releases only lighting cues to the venue. The film uses a scripted local prototype. The party shown in the film, the operating system, its agents and the access checks are fictional. The prototype does not operate real hardware or certify live event safety.

## Render

Run in this directory on Linux with Python 3.12, FFmpeg with libx264, and the fonts-urw-base35 package. The three Inter instances are bundled under the SIL Open Font License. Reserve 3 GB for intermediate files and exports.

```sh
python -m pip install -r requirements.txt
python tests.py
python subtitles.py
python poster.py
bash build.sh
bash web.sh
python -m http.server 8080 --bind 127.0.0.1
```

Open http://127.0.0.1:8080. The player loads film.mp4 and cut.mp4 and their matching optional Simplified Chinese tracks. The web files are separate 1280 × 720 renders. Both masters are 3840 × 2160, 30 fps progressive BT.709 with 48 kHz stereo AAC. After synthesis, run `python render.py 768 10 0 44 A.mp4` and `bash preview.sh` for a fast proof. For the stills test, use `python test.py 2 12 25 48 57 78 96 105 117`.

## Timeline

| Seconds | Action | Code |
|---|---|---|
| 0–24 | The play button becomes a hyperlink, a message, a prompt, then a spatial object | eras.py |
| 24–44 | POST boots. An intent calls up the Algarve archive | studio.py |
| 44–60 | Filter favorites, select two sources, extract four swatches | studio.py, model.py |
| 60–78 | Color spreads through the waveform. The percussion accelerates with the dial | studio.py, beat.py |
| 78–94 | Pulse, Prism and Guard prepare output. A one-show grant excludes the files | studio.py, model.py |
| 94–108 | A watch hands the show to a projected light sculpture | concert.py |
| 108–120 | Cards, half a second of silence, reverse resampling, four-note signature | studio.py, beat.py |

The edit list in export.sh selects whole seconds from closed GOPs. beat.py renders a separate short mix and replaces one second with a reverse cue. inspect_media.py decodes every frame and checks for sudden luminance reversals. The review process also uses native frame and audio sampling. The creative assets and recordings from the reference tutorial are excluded.

## Materials

The coastal album in coast.png comes from the original POST project, created with OpenAI image generation. All motion, type, controls, crowds, stage lighting and geometry are drawn in code. beat.py synthesizes the score, drums, interface sounds and tape stop from oscillators and noise, without samples. Surf.wav represents a simulated file in the prototype. No external AI or streaming service is required to render.
