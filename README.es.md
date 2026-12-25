# IA no es amor — lo que la IA no puede hacer (y lo que te ayuda a hacer)

[![IA no es amor](guia/assets/banner-es.jpg)](https://inematds.github.io/ia-n-amor/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

Seis comerciales emotivos hechos con IA (Agnes + Kling) sobre el límite de la IA, y el kit abierto para que hagas los tuyos.

**Guía (PT · EN · ES):** https://inematds.github.io/ia-n-amor/guia/es/ · Contenido abierto y gratuito de [INEMA.CLUB](https://inema.club).

## Qué es

Un kit gratis con **6 comerciales de 30 a 36 segundos hechos con IA** y todo lo que los hizo: los guiones, los prompts y los programas.
Tres comerciales muestran lo que la IA nunca va a saber (el olor de la cocina de la abuela, el grito del padre en la tribuna, seis años de espera por un abrazo).
Tres muestran lo que ella ayudó a alguien a tener el valor o la capacidad de hacer (la carta al padre, la pastelería, la primera nota).
La guía explica también por qué la "IA villana" se volvió publicidad fácil y cómo usar ese contraste en tu proyecto sin mentir.

- **Roadmap (entender):** la [guía](https://inematds.github.io/ia-n-amor/guia/es/), con las 4 partes.
- **Playbook (construir desde cero):** [PLAYBOOK.md](PLAYBOOK.md).
- **Kit (usar):** la carpeta `kit/` de este repositorio.

## La idea

Un comercial de fin de año de una marca de chocolate abrió con una pregunta escrita en un chat de IA y cerró con:
"el amor no es inteligente, ni artificial". La IA se volvió la villana fácil de la publicidad emotiva (ver [FONTES.md](FONTES.md)).
Este proyecto toma los dos extremos:

| Serie | Enfoque | Comerciales |
|---|---|---|
| **A — "La IA no sabe"** | IA villana: sabe el dato, no sabe el sentimiento | la receta de la abuela · la tribuna · el desembarque |
| **B — "La IA no es amor, pero puede ser el puente"** | la IA hace lo que no tenías el valor o la capacidad de hacer | la carta al padre · la pastelería de Doña Cida · la primera nota de Don Antônio |

## El kit

```
kit/
├── motor/
│   ├── comercial.py   # orquesta todo a partir de un spec JSON
│   ├── agnes.py       # imagen (anclas y cuadros) + clip de objeto/detalle — Agnes AI
│   ├── kling.py       # clip de rostro/emoción — Kling con TU suscripción (CLI oficial)
│   ├── voz.py         # narración con voz clonada local + verificación por transcripción
│   └── graficos.py    # pantalla fría del chat y cartela final (texto exacto, en código)
├── comerciais/        # los 6 guiones en JSON (a1…a3, b1…b3) — copia uno para hacer el tuyo
└── prompts/           # guion, imagen y movimiento, IA villana en tu proyecto, valor y capacidad
```

Requisitos previos: Python 3 + Pillow, ffmpeg (con libass), `AGNES_API_KEY` en un `.env`, la CLI `kling`
(`npm i -g @klingai/cli-global` + `kling login`), un TTS local con tu voz (usamos
[inemavox](https://github.com/inematds/inemavox) con Chatterbox). La banda sonora se genera en código (`trilha.py`); para usar tu propia música con licencia, guárdala en `obra/<id>/musica.wav`.

## Cuánto cuesta

La guía y el kit son gratuitos. Necesitas una suscripción de Claude Code o de Codex; Agnes no cobró nada en la medición del 04/12/2026. Solo pagas Kling si quieres rostros en movimiento: 8 créditos por segundo de video. Revisa el precio en el sitio oficial.

- **🧠 IA:** La IA de tu suscripción ayuda a escribir el guion y a ejecutar los programas. Eso gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** Voz clonada, revisión del habla, pantalla del chat, música y montaje se ejecutan en tu computadora, sin cobro por uso.
- **🔌 Servicio externo:** Agnes: gratis, con cuota y fila lenta. Kling: gasta créditos de la suscripción. ElevenLabs: voz opcional, puede cobrar por uso.

## Qué incluye el kit

Este kit te ayuda a hacer un comercial corto que emocione, con tu propia historia, usando la IA en la producción sin fingir que ella siente. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[12 guiones de comerciales](kit/comerciais)**: incluyen la pregunta en el chat, cinco escenas, los diálogos y la frase final. Puedes copiar uno y adaptarlo a tu historia.
- **[12 fichas con prompts listos para copiar](kit/prompts/comerciais)**: te muestran, escena por escena, qué pegar en los generadores de imágenes y video, qué narrar y en qué orden montar las escenas.
- **[Prompt de guion (en portugués)](kit/prompts/01-roteiro-comercial.md)**: guía a tu IA para escribir un comercial de 30 a 40 segundos que empieza en el chat y sigue con cinco escenas y una frase final.
- **[Prompts de imagen y movimiento](kit/prompts/02-imagem-e-movimento.md)**: te enseñan a pedir cada escena, mantener el mismo rostro entre escenas y elegir el generador para cada clip.
- **[La IA villana en tu proyecto (en portugués)](kit/prompts/03-ia-vila-no-seu-projeto.md)**: te ayuda a descubrir qué ofrece tu negocio que nadie más ofrece y a comprobar si cada frase del anuncio es cierta.
- **[Prompts para lo que no tenías valor de hacer (en portugués)](kit/prompts/04-coragem-e-capacidade.md)**: te ayudan a escribir esa carta, tener una conversación difícil o dar el primer paso con tu negocio. La IA hace preguntas y la historia sigue siendo tuya.
- **[6 prompts sobre lo que la IA no puede hacer (en portugués)](kit/prompts/05-o-que-a-ia-nao-consegue.md)**: distinguen los datos de los vínculos humanos, hacen preguntas y te ayudan a contar la historia que solo tú viviste.
- **[El programa que monta el comercial](kit/motor/comercial.py)**: lee el guion, ejecuta cada paso y junta las escenas, la voz, los subtítulos y la música en un video horizontal o vertical.

**Lo que también incluye**

- **[Generadores de escenas, pantallas y música](kit/motor)**: le piden imágenes a Agnes y clips a Agnes o a Kling, crean la pantalla del chat y la de la frase final, y generan una pista sencilla de piano.
- **[Narración verificada](kit/motor/voz.py)**: genera la narración con tu voz clonada, la transcribe y la vuelve a generar si la transcripción coincide en menos de un 85 % con el texto, con un máximo de tres intentos.
- **[Playbook, el paso a paso (en portugués)](PLAYBOOK.md)**: te lleva de una carpeta vacía al video terminado y te muestra cómo revisar cada paso, cuánto costó el proceso y cuáles son los errores más comunes.
- **[Fuentes de la investigación (en portugués)](FONTES.md)**: reúne artículos sobre marcas que usan la IA como villana, para que puedas comprobar lo que afirma la guía.

## Instalación técnica

Los requisitos previos (versiones probadas), el costo medido, el árbol de archivos y cada paso con su verificación están en el [PLAYBOOK.md](PLAYBOOK.md). Resumen:

- Python 3 con `numpy`, `scipy`, `Pillow`; `ffmpeg`; fuentes Montserrat ExtraBold y DejaVu Sans.
- Agnes: `AGNES_API_KEY=<SUA_CHAVE>` en un `.env` en la raíz (fuera del git).
- Kling: CLI oficial `kling` con la sesión iniciada en tu suscripción (`kling login`).
- Voz: [inemavox](https://github.com/inematds/inemavox) (Chatterbox + Whisper) con un wav de tu voz en `VOZ_REF`, o tus grabaciones en `obra/<id>/voz/`.
- Prueba sin IA: `cd kit/motor && python3 trilha.py /tmp/m.wav --seg 30` (genera 30 s de pista musical).

## El proceso, de principio a fin

| # | Paso | Comando | Quién |
|---|---|---|---|
| 1 | Elegir el enfoque (A o B) y escribir el guion | `kit/prompts/01-roteiro-comercial.md` | 🧠 tú + IA |
| 2 | Guardar el guion como spec | copiar `kit/comerciais/a1-receita.json` | 🧠 |
| 3 | Generar anclas y cuadros, y verificar | `python3 kit/motor/comercial.py <spec> --ate imagens` | ⚙️ Agnes |
| 4 | Generar y verificar la narración | `… --ate voz` | ⚙️ voz local + Whisper |
| 5 | Animar las escenas (Kling para rostro, Agnes para detalle) | `… --ate clipes` | ⚙️ Kling + Agnes |
| 6 | Pantalla del chat, cartela y música | `… --ate musica` | ⚙️ |
| 7 | Montar (disolvencia, subtítulos, −14 LUFS) y sacar la hoja de contacto | `… --folha` | ⚙️ ffmpeg |
| 8 | Mirar la hoja y el video; rehacer solo la escena torcida (borra su archivo y ejecuta de nuevo) | — | 🧠 |
| 7b | **Kit barato (solo imágenes y voz, sin Kling):** se salta el paso 5; cada escena es una imagen fija con movimiento de cámara hecho en código | `… --modo imagens [--formato 916] --folha` → `saida/<id>[-916]-imagens.mp4` | ⚙️ ffmpeg |
| 9 | Publicar (YouTube, Telegram) | `yt-pubx` / tema en Telegram | ⚙️ |

Costo medido: Kling `v3_0_turbo` 720p = **8 créditos por segundo** (un clip de 5 s = 40). Agnes: gratis, cola lenta.

## Licencia
MIT. Los comerciales son originales; no se usa ninguna marca, personaje ni fragmento de comerciales de terceros.
