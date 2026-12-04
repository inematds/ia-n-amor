# IA ≠ amor — o que a IA não pode fazer (e o que ela te ajuda a fazer)

Seis comerciais emocionais feitos com IA (Agnes + Kling) sobre o limite da IA, e o kit aberto para você fazer os seus.

**Guia (PT · EN · ES):** https://inematds.github.io/ia-n-amor/guia/ · Conteúdo aberto e gratuito do [INEMA.CLUB](https://inema.club).

## A ideia

Um comercial de fim de ano de uma marca de chocolate abriu com uma pergunta digitada num chat de IA e fechou com:
"o amor não é inteligente, nem artificial". A IA virou a vilã fácil da publicidade emocional (ver [FONTES.md](FONTES.md)).
Este projeto pega as duas pontas:

| Série | Abordagem | Comerciais |
|---|---|---|
| **A — "A IA não sabe"** | IA vilã: ela sabe o dado, não sabe o sentimento | a receita da vó · a arquibancada · o desembarque |
| **B — "A IA não é amor, mas pode ser a ponte"** | a IA faz o que você não tinha coragem ou capacidade de fazer | a carta para o pai · a confeitaria da Dona Cida · o primeiro bilhete do Seu Antônio |

## O kit

```
kit/
├── motor/
│   ├── comercial.py   # orquestra tudo a partir de um spec JSON
│   ├── agnes.py       # imagem (âncoras e quadros) + clipe de objeto/detalhe — Agnes AI
│   ├── kling.py       # clipe de rosto/emoção — Kling pela SUA assinatura (CLI oficial)
│   ├── voz.py         # narração com voz clonada local + conferência por transcrição
│   └── graficos.py    # tela fria do chat e cartela final (texto exato, em código)
├── comerciais/        # os 6 roteiros em JSON (a1…a3, b1…b3) — copie um para fazer o seu
└── prompts/           # roteiro, imagem e movimento, IA vilã no seu projeto, coragem e capacidade
```

Pré-requisitos: Python 3 + Pillow, ffmpeg (com libass), `AGNES_API_KEY` num `.env`, a CLI `kling`
(`npm i -g @klingai/cli-global` + `kling login`), um TTS local com a sua voz (usamos o
[inemavox](https://github.com/inematds) com Chatterbox) e uma música livre de direitos.

## O processo, do início ao fim

| # | Passo | Comando | Quem |
|---|---|---|---|
| 1 | Escolher a abordagem (A ou B) e escrever o roteiro | `kit/prompts/01-roteiro-comercial.md` | 🧠 você + IA |
| 2 | Salvar o roteiro como spec | copiar `kit/comerciais/a1-receita.json` | 🧠 |
| 3 | Gerar âncoras e quadros, e conferir | `python3 kit/motor/comercial.py <spec> --ate imagens` | ⚙️ Agnes |
| 4 | Gerar e conferir a narração | `… --ate voz` | ⚙️ voz local + Whisper |
| 5 | Animar as cenas (Kling para rosto, Agnes para detalhe) | `… --ate clipes` | ⚙️ Kling + Agnes |
| 6 | Tela do chat, cartela e música | `… --ate musica` | ⚙️ |
| 7 | Montar (dissolve, legenda, −14 LUFS) e tirar a folha de contato | `… --folha` | ⚙️ ffmpeg |
| 8 | Olhar a folha e o vídeo; refazer só a cena torta (apague o arquivo dela e rode de novo) | — | 🧠 |
| 9 | Publicar (YouTube, Telegram) | `yt-pubx` / tópico no Telegram | ⚙️ |

Custo medido: Kling `v3_0_turbo` 720p = **8 créditos por segundo** (um clipe de 5 s = 40). Agnes: grátis, fila lenta.

## Licença
MIT. Os comerciais são originais; nenhuma marca, personagem ou trecho de comercial de terceiros é usado.
