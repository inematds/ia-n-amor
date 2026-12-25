# AI is not love — what AI can't do (and what it helps you do)

[![AI is not love](guia/assets/banner-en.jpg)](https://inematds.github.io/ia-n-amor/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

Six emotional commercials made with AI (Agnes + Kling) about the limits of AI, and the open kit so you can make your own.

**Guide (PT · EN · ES):** https://inematds.github.io/ia-n-amor/guia/en/ · Open and free content from [INEMA.CLUB](https://inema.club).

## What it is

A free kit with **6 commercials of 30 to 36 seconds made with AI** and everything that made them: the scripts, the prompts, and the programs.
Three commercials show what AI will never know (the smell of grandma's kitchen, a father's shout from the stands, six years of waiting for a hug).
Three show what it helped someone find the courage or the ability to do (the letter to the father, the bakery, the first note).
The guide also explains why the "villain AI" became easy advertising and how to use that contrast in your project without lying.

- **Roadmap (understand):** the [guide](https://inematds.github.io/ia-n-amor/guia/en/), with its 4 parts.
- **Playbook (build from scratch):** [PLAYBOOK.md](PLAYBOOK.md).
- **Kit (use):** the `kit/` folder of this repository.

## The idea

A year-end commercial from a chocolate brand opened with a question typed into an AI chat and closed with:
"love is not intelligent, nor artificial". AI became the easy villain of emotional advertising (see [FONTES.md](FONTES.md)).
This project takes both sides:

| Series | Approach | Commercials |
|---|---|---|
| **A — "AI doesn't know"** | Villain AI: it knows the data, it doesn't know the feeling | grandma's recipe · the stands · the arrivals gate |
| **B — "AI is not love, but it can be the bridge"** | AI does what you lacked the courage or ability to do | the letter to the father · Dona Cida's bakery · Seu Antônio's first note |

## The kit

```
kit/
├── motor/
│   ├── comercial.py   # orchestrates everything from a JSON spec
│   ├── agnes.py       # image (anchors and frames) + object/detail clip — Agnes AI
│   ├── kling.py       # face/emotion clip — Kling through YOUR subscription (official CLI)
│   ├── voz.py         # narration with a local cloned voice + transcription check
│   └── graficos.py    # cold chat screen and end card (exact text, in code)
├── comerciais/        # the 6 scripts in JSON (a1…a3, b1…b3) — copy one to make yours
└── prompts/           # script, image and motion, villain AI in your project, courage and ability
```

Prerequisites: Python 3 + Pillow, ffmpeg (with libass), `AGNES_API_KEY` in a `.env`, the `kling` CLI
(`npm i -g @klingai/cli-global` + `kling login`), a local TTS with your voice (we use
[inemavox](https://github.com/inematds/inemavox) with Chatterbox). The soundtrack is generated in code (`trilha.py`); to use your own licensed music, save it as `obra/<id>/musica.wav`.

## How much it costs

The guide and the kit are free. You need a Claude Code or Codex subscription; Agnes charged nothing when measured on 12/04/2026. You only pay for Kling if you want faces in motion: 8 credits per second of video. Check the price on the official site.

- **🧠 AI:** The AI from your subscription helps write the script and run the programs. This uses up your plan's limit.
- **⚙️ Software, no AI:** Cloned voice, speech check, chat screen, music and assembly run on your computer, with no charge per use.
- **🔌 External service:** Agnes: free, with a quota and a slow queue. Kling: spends credits from your subscription. ElevenLabs: optional voice, may charge per use.

## What’s in the kit

This kit helps you turn your own story into a short commercial that moves people, using AI in production without pretending it feels anything. Here’s what you get:

**The main pieces**

- **[12 commercial scripts](kit/comerciais)**: give you the question typed into the chat, five scenes, the lines, and the final line. Copy one and adapt it to your own story.
- **[12 ready-to-use prompt sheets](kit/prompts/comerciais)**: show you what to paste into the image and video generators for each scene, what to narrate, and what order to put everything in.
- **[Script prompt (in Portuguese)](kit/prompts/01-roteiro-comercial.md)**: guides your AI as it writes a 30- to 40-second commercial that opens in the chat, runs through five scenes, and closes with a final line.
- **[Image and motion prompts](kit/prompts/02-imagem-e-movimento.md)**: show you how to prompt each scene, keep faces consistent across scenes, and choose the right generator for each clip.
- **[The villain AI in your project (in Portuguese)](kit/prompts/03-ia-vila-no-seu-projeto.md)**: helps you find what only your business can offer and check whether every line in the ad is true.
- **[Prompts for what you never had the courage to do (in Portuguese)](kit/prompts/04-coragem-e-capacidade.md)**: help you write a letter, have a difficult conversation, or start your first business. The AI asks the questions, and the story stays yours.
- **[6 prompts about what AI can't do (in Portuguese)](kit/prompts/05-o-que-a-ia-nao-consegue.md)**: help you tell the difference between data and human connection, ask questions, and guide you as you tell a story only you lived.
- **[The program that assembles the commercial](kit/motor/comercial.py)**: reads the script, runs each step, and combines the scenes, narration, captions, and music into a horizontal or vertical video.

**What else comes with the kit**

- **[Scene, screen, and music generators](kit/motor)**: request images from Agnes and clips from Agnes or Kling, create the chat screen and final line, and make a simple piano track.
- **[Narration checked against the script](kit/motor/voz.py)**: generates each line in your cloned voice, transcribes it, and tries again if it matches less than 85% of the script text, up to three attempts total.
- **[Step-by-step playbook (in Portuguese)](PLAYBOOK.md)**: takes you from an empty folder to a finished video, with checks at every step, measured costs, and common mistakes.
- **[Research sources (in Portuguese)](FONTES.md)**: collects articles about brands that cast AI as the villain so you can check the guide's claims.

## Technical installation

Prerequisites (tested versions), measured cost, the file tree, and each step with its check are in [PLAYBOOK.md](PLAYBOOK.md). Summary:

- Python 3 with `numpy`, `scipy`, `Pillow`; `ffmpeg`; Montserrat ExtraBold and DejaVu Sans fonts.
- Agnes: `AGNES_API_KEY=<SUA_CHAVE>` in a `.env` at the root (outside git).
- Kling: official `kling` CLI logged in to your subscription (`kling login`).
- Voice: [inemavox](https://github.com/inematds/inemavox) (Chatterbox + Whisper) with a wav of your voice in `VOZ_REF`, or your own recordings in `obra/<id>/voz/`.
- Test without AI: `cd kit/motor && python3 trilha.py /tmp/m.wav --seg 30` (generates 30 s of soundtrack).

## The process, from start to finish

| # | Step | Command | Who |
|---|---|---|---|
| 1 | Choose the approach (A or B) and write the script | `kit/prompts/01-roteiro-comercial.md` | 🧠 you + AI |
| 2 | Save the script as a spec | copy `kit/comerciais/a1-receita.json` | 🧠 |
| 3 | Generate anchors and frames, and check them | `python3 kit/motor/comercial.py <spec> --ate imagens` | ⚙️ Agnes |
| 4 | Generate and check the narration | `… --ate voz` | ⚙️ local voice + Whisper |
| 5 | Animate the scenes (Kling for faces, Agnes for detail) | `… --ate clipes` | ⚙️ Kling + Agnes |
| 6 | Chat screen, end card, and music | `… --ate musica` | ⚙️ |
| 7 | Assemble (dissolve, subtitles, −14 LUFS) and pull the contact sheet | `… --folha` | ⚙️ ffmpeg |
| 8 | Review the sheet and the video; redo only the bad scene (delete its file and run again) | — | 🧠 |
| 7b | **Budget kit (images and voice only, no Kling):** skips step 5; each scene becomes a still image with a camera move done in code | `… --modo imagens [--formato 916] --folha` → `saida/<id>[-916]-imagens.mp4` | ⚙️ ffmpeg |
| 9 | Publish (YouTube, Telegram) | `yt-pubx` / Telegram topic | ⚙️ |

Measured cost: Kling `v3_0_turbo` 720p = **8 credits per second** (a 5 s clip = 40). Agnes: free, slow queue.

## License
MIT. The commercials are original; no brand, character, or excerpt from third-party commercials is used.
