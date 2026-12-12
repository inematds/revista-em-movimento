# Bring your comic to life

The kit uses the same engine for all four episodes. To create another one, update the manifest and replace the artwork and voice files.

```text
Message → story → JPEG scenes + voice → review MP4 → comprehension test → approved MP4
```

## Before you start

The example was put together on Linux with Python 3.12, Pillow 10.2, and FFmpeg 6.1. The local assembly process uses free software and can run offline after installation. You can create new illustrations with the tool of your choice.

## Files

| Path | Purpose |
|---|---|
| `motor.py` | Reads the scenes, animates the framing, assembles the spoken lines, and exports the video |
| `conferir_mensagem.py` | Releases the cut associated with a completed comprehension review |
| `requirements.txt` | Dependency for video assembly |
| `episodios/eddie-devagar-v3/` | First episode, with its manifest, artwork, and voice recordings |
| `episodios/ultimo-trem-v2/` | Second episode, in the same format |
| `guia/` | Guide in three languages and finished shorts to watch |

## 1. Run the example

⚙️ Start in an empty folder with Git, Python, and FFmpeg installed.

```bash
git clone https://github.com/inematds/revista-em-movimento.git
cd revista-em-movimento
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
mkdir -p saida
python3 motor.py episodios/eddie-devagar-v3/episodio.json --check
```

The validation should report thirteen scenes and display the message `entradas válidas`.

## 2. Create the sequence

🧠 Open Codex and use GPT‑6.2 Astra through your subscription. Use this prompt as a starting point.

> Use GPT-6.2 Astra in Codex. Read AGENTS.md and the PLAYBOOK. My idea: [your story]. Before breaking it into storyboard panels, propose in one sentence what the audience should understand. Define which conflict opens the video, which clues need to appear, and why the ending happens. Save the brief to `mensagem.json` before writing the narration. Write the narration as a continuous script, then divide the spoken lines by scene and assemble an MP4 for review using my images and recordings. Use the comprehension test in the PLAYBOOK to approve the final version for release.

Create `episodios/minha-historia/` and save the artwork, recordings, and `episodio.json` manifest there. A one-scene manifest looks like this.

```json
{
  "titulo": "A carta no deserto",
  "edicao": "03",
  "cor": "#B44730",
  "cenas": [
    {
      "arte": "01.jpg",
      "voz": "01.wav",
      "segundos": 4.2,
      "texto": "O vento trouxe uma carta sem remetente.",
      "camera": [0.48, 0.55]
    }
  ]
}
```

The filenames must match the names in the manifest. The camera interprets [x, y] as fractions of the image width and height, and the voice recording can extend the scene's duration.

In Codex, open the kit root folder, which contains `motor.py`. After saving all three files, validate your episode.

```bash
python3 motor.py episodios/minha-historia/episodio.json --check
```

## 3. Check the contact sheet before exporting

⚙️ Review the images at the start and end of each scene.

```bash
python3 motor.py episodios/ultimo-trem-v2/episodio.json --size 540 --sheet saida/trem-folha.jpg
```

To check your own short, replace `ultimo-trem-v2` with `minha-historia` in the manifest path.

If a speech bubble covers a face, move it in the manifest and generate a new contact sheet. If the text only fits at a small font size, cut a few words and generate the sheet again.

## 4. Export and review

⚙️ Render the video and inspect its file properties.

```bash
python3 motor.py episodios/ultimo-trem-v2/episodio.json --out saida/ultimo-trem.mp4
ffprobe -v error -show_entries stream=codec_name,width,height saida/ultimo-trem.mp4
```

To export your own short, replace `ultimo-trem-v2` with `minha-historia` in the example paths.

The file contains 1080 × 1920 H.264 video and AAC audio. Watch it on your phone and check the order of events, the speech bubbles, and the end of each spoken line.

With the new episode in the indicated folder, run these commands to check and render it.

```bash
python3 motor.py episodios/minha-historia/episodio.json --size 540 --sheet saida/minha-historia.jpg
python3 motor.py episodios/minha-historia/episodio.json --out saida/minha-historia.mp4
```

## 5. Test whether the message got through

Before production, write the four answers below in `mensagem.json`. Keep the brief with the people who prepare and review the video.

| What to define | What to record |
|---|---|
| Hook | The conflict or question the audience should pick up on in the first five seconds and why it matters. |
| Message | One sentence stating what the audience should understand after watching. |
| Cause | The sequence linking the initial clue, the decisive action, and the consequence, along with the scene that makes each link visible or audible. |
| Ending | The line or image that answers the question raised at the start. |

```json
{
  "gancho": "What draws attention in the opening.",
  "mensagem": "The idea that should stay with the viewer.",
  "causa": "The clue, action, and consequence.",
  "desfecho": "The scene that answers the opening."
}
```

In **Eddie**, the rule raises the question of how he wins. His glance sets up the clue. The phone helps the audience understand the reflection. The ending needs to make clear that thinking before acting costs his rival a moment. In **The Last Train**, the audience needs to see or hear early on that the train driver stops only if they see the signal light. That way, Rosa’s lantern makes sense before we hear the brakes. The stopped clock can mark the time, but the train stops because of the light.

### Run the test with the final MP4

1. ⚙️ Prepare the form for the cut the viewer will watch.

   ```bash
   python3 conferir_mensagem.py saida/minha-historia.mp4 mensagem.json --preparar > revisao.json
   ```

2. 🧠 Send only the MP4 and the four questions from the form to a member of the intended audience who has no prior context. Ask them to watch the first five seconds without sound and answer the question about the hook. Then have them restart and watch to the end with sound. Record each answer in their own words and ask them to identify the scene, moment, or line that supports it. They can say if anything was unclear. Conduct the review without showing them the brief, the script, or the expected answers.

3. 🧠 The person checking the review compares the recorded answers with `mensagem.json`. Record the viewer’s name in `revisor`, the verifier’s name in `responsavel_pela_conferencia`, and whether it was a blind review in `assistiu_sem_ver_a_ficha`. Fill in `corresponde_a_ficha` for each item. Accept different wording that preserves the meaning and identifies the same cause. If the viewer says they did not understand, only repeats the actions, attributes the ending to the wrong cause, or fills a gap with an assumption, mark `false`. Fix the line or image where the story failed to show the link and repeat the test with a new person or in a fresh session. A high score or an accurate transcript does not replace the test.

4. ⚙️ Release the copy for publication only after recording all four answers.

   ```bash
   python3 conferir_mensagem.py saida/minha-historia.mp4 mensagem.json revisao.json \
     --liberar aprovados/minha-historia-v1.mp4
   ```

   The output should say `Revisão de compreensão aprovada para este MP4`. If the review is incomplete, any answer is not marked as matching the brief, or the MP4 or the brief has changed, the command exits with an error and does not create the copy. Use the approved copy to publish. For a new approved cut, choose a different destination such as `aprovados/minha-historia-v2.mp4`. If that destination already exists, the command preserves the existing version and returns an error. The program checks the review record and the files. The viewer demonstrates their understanding, and another person compares their answers with the brief.

## Run it again

Rendering starts on demand. Each run prints its result in the terminal. To diagnose a failure, use `--check` and look for the scene number in the error message. If a scene is silent, check that the manifest includes `voz` and that the file contains an audio signal. If the final line is too long, measure the recording's duration before rendering.
