# POST / 2050

**Beyond the screen. Into your life.**

[Watch the film and open the interactive studio](https://post-2050-isle.vercel.app/) · [Download the web film](https://post-2050-isle.vercel.app/POST-2050.mp4)
![POST / Isle Systems](poster.jpg)

Low Water is a two-minute concept film for a fictional operating system by Isle Systems. A sound artist turns a coastal field recording into a light performance. The same gesture that once pressed Play on a desktop now grants a stage permission to perform a work once.

## Play and explore

Run `python server.py` with aiohttp installed, then visit http://127.0.0.1:3655. The local player prefers POST-2050.mp4 in the site directory and falls back to the hosted film when absent. Select Chinese subtitles in the player. Open Studio runs a separate local Canvas study of motion, hues and timed access. The simulated grant expires after eight seconds in this study. The browser sends no personal media to any service.

## Render

The production target is 3840 × 2160 at 24 fps, 48 kHz stereo, SDR BT.709. On Linux use Python 3.12, G++, FFmpeg with libx264, fonts-urw-base35 and fonts-dejavu-core. The font locations are explicit in studio.py and history.py. Run these commands from this directory.

```bash
python -m pip install -r requirements.txt
python score.py
bash build.sh
bash web.sh
```

The 4K master goes to ../shared/POST-2050.mp4. The optional web build writes a 720p copy here. The intermediate silent movies can be deleted after muxing. No network services are needed at render time. A short check can be made with `python render.py 768 8 32 44 sample.mp4`. Use `python test.py 4 10 16 32 35 40 66 85 103` for a contact sheet.

## Shot map

| Time | Story | Technique |
| --- | --- | --- |
| 00–06 | A cursor becomes a waveform | 480 × 336 framebuffer, simulated CRT and keyed chassis |
| 06–12 | The wave becomes a download | Hand-built desktop and browser |
| 12–18 | A message in a pocket | Rotating handset and touch animation |
| 18–24 | “What does it look like?” | A sound becomes light |
| 24–32 | Space replaces the frame | Perspective camera through a field of memory fragments |
| 32–44 | POST boots | C++ 3D sculpture and geometric wordmark |
| 44–64 | A request becomes a working surface | Intent parsing, spring transitions and projected sinusoids |
| 64–72 | Algarve, June 2048 | Projected orbits, location links and selected sources |
| 72–80 | Pulse, Prism and Guard | Parallel analysis and verification |
| 80–87 | The light field moves to a wall | Projected transfer from a tabletop controller |
| 87–94 | One performance | Permission receipt, local originals |
| 94–108 | Quiet mode and performance | Studio and theatre plates with procedural light and particles |
| 108–120 | The wave folds into the O | Particle convergence and a four-note signature |

## Model and materials

Run `python core.py` to enter the example commands one at a time. The film replays them from the event table. Intent recognition is keyword-based. The six records, tempo, colour count and verification results are simulated. No general-purpose agent, actual stage control or hardware security is claimed. See DESIGN.md for the operating model.

The software-rendered visuals use Skia, NumPy and the local C++ renderer. The coastal album and three scene plates in coast.png and set.png were generated for this project with OpenAI image generation. The artist, audience and buildings are still imagery. Their lighting, projected graphics, particles and camera framing are animated in code. The score, melody, transients and interface sounds are synthesized in score.py. No samples, stock music or third-party product UI assets are bundled.
