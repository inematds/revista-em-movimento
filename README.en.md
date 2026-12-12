# Revista em Movimento

![Revista em Movimento](guia/assets/banner.jpg)

[Português](README.md) · [English](README.en.md) · [Español](README.es.md) · [Guide and short films](guia/en/index.html) · [Playbook](PLAYBOOK.en.md)

## What it is

Lots of good stories go untold because making a video seems hard. With this free kit from INEMA, you break your story into parts and add a drawing and a line of narration to each one. The program puts them together into a vertical video that looks like a comic book. You can use your own drawings or ask AI to make them, as in the examples. Use it to preserve a family story, warn someone about a scam, or tell a fictional story.

- [The Story Grandma Used to Tell](guia/assets/historia-da-vo.mp4) — A grandson records his grandmother, and her story becomes a family film.
- [Mom, I Changed My Number](guia/assets/mae-troquei-de-numero.mp4) — A phone call stops a scam.
- [The Slowest Gunslinger in the West](guia/assets/eddie-devagar-v3.mp4) — Eddie Devagar faces a showdown at noon.
- [The Last Train from Santa Poeira](guia/assets/ultimo-trem-v2.mp4) — Rosa needs to get the engineer's attention before the train goes by without stopping.

GPT‑6.2 Astra in Codex wrote the video assembly engine. The examples use illustrations from Codex ImageGen and locally generated narration from inemavox. You can render them with the files included in the kit.

## The process from start to finish

1. 🧠 Write in one sentence what you want the audience to understand. Define the hook, the clues, and what connects the action to the ending.
2. 🧠 Write the narration as a continuous script, divide it into scenes, and prepare one JPEG and one voice recording per scene.
3. ⚙️ Validate the manifest, generate a contact sheet, and render an MP4 for review.
4. 🧠 Ask someone to watch the cut without seeing your planning sheet and explain the conflict, the message, and what causes the ending in their own words. Use their answer to fix anything that was missing.
5. ⚙️ Release only the verified MP4 for publication using `conferir_mensagem.py`.

## Installation

Tested on Linux with Python 3.12, Pillow 10.2, and FFmpeg 6.1. Use Python 3.10 or later and make sure FFmpeg with libx264 is available from the terminal.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
ffmpeg -version
```

Run the following commands from the repository root.

```bash
python motor.py episodios/eddie-devagar-v3/episodio.json --check
python motor.py episodios/eddie-devagar-v3/episodio.json --size 540 --sheet saida/eddie-folha.jpg
python motor.py episodios/eddie-devagar-v3/episodio.json --out saida/eddie-devagar.mp4
python motor.py episodios/ultimo-trem-v2/episodio.json --out saida/ultimo-trem.mp4
```

The default is 1080 × 1920 at 24 frames per second. Use `--size 540` for a lower-resolution preview. The engine extends a scene when a voice recording runs longer than the requested duration. The contact sheet shows the first and last frame of each scene.

## Adapt an episode

Copy a folder from `episodios/`. Replace the images and voice recordings, then edit `episodio.json`. `segundos` sets the minimum duration. The optional `camera` field takes `[x,y]` coordinates from 0 to 1, measured from the top-left corner. `balao` is optional, and you can set its position with `balao_lado` and `balao_y`. Omit `voz` to make the scene silent.

The revised editions include the full narration in each episode's `narracao.txt`. Use `balao_em` to set when a speech bubble appears, in seconds from the start of the scene. The guide's CC menu offers full captions in Portuguese.
