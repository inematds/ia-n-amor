# IA não é amor — o que a IA não pode fazer (e o que ela te ajuda a fazer)

[![IA não é amor](guia/assets/banner.jpg)](https://inematds.github.io/ia-n-amor/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

Seis comerciais emocionais feitos com IA (Agnes + Kling) sobre o limite da IA, e o kit aberto para você fazer os seus.

**Guia (PT · EN · ES):** https://inematds.github.io/ia-n-amor/guia/ · Conteúdo aberto e gratuito do [INEMA.CLUB](https://inema.club).

## O que é

Um kit grátis com **6 comerciais de 30 a 36 segundos feitos com IA** e tudo o que os fez: os roteiros, os prompts e os programas.
Três comerciais mostram o que a IA nunca vai saber (o cheiro da cozinha da vó, o grito do pai na arquibancada, seis anos de espera por um abraço).
Três mostram o que ela ajudou alguém a ter coragem ou capacidade de fazer (a carta para o pai, a confeitaria, o primeiro bilhete).
O guia explica também por que a "IA vilã" virou publicidade fácil e como usar esse contraste no seu projeto sem mentir.

- **Roadmap (entender):** o [guia](https://inematds.github.io/ia-n-amor/guia/), com as 4 partes.
- **Playbook (construir do zero):** [PLAYBOOK.md](PLAYBOOK.md).
- **Kit (usar):** a pasta `kit/` deste repositório.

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
├── comerciais/        # os 12 roteiros em JSON (a1…d3) — copie um para fazer o seu
└── prompts/           # roteiro, imagem e movimento, IA vilã no seu projeto, coragem e capacidade,
                       # e 05: o que a IA não consegue (estratégia + 6 prompts)
```

Pré-requisitos: Python 3 + Pillow, ffmpeg (com libass), `AGNES_API_KEY` num `.env`, a CLI `kling`
(`npm i -g @klingai/cli-global` + `kling login`), um TTS local com a sua voz (usamos o
[inemavox](https://github.com/inematds/inemavox) com Chatterbox). A trilha é gerada em código (`trilha.py`); para usar uma música sua, com licença, salve-a em `obra/<id>/musica.wav`.

## Quanto custa

O guia e o kit são gratuitos. Você precisa de uma assinatura do Claude Code ou do Codex; a Agnes não cobrou nada na medição de 04/12/2026. Só paga o Kling se quiser rostos em movimento: 8 créditos por segundo de vídeo. Confira o preço no site oficial.

- **🧠 IA:** A IA da sua assinatura ajuda a escrever o roteiro e a rodar os programas. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Voz clonada, conferência da fala, tela do chat, música e montagem rodam no seu computador, sem cobrança por uso.
- **🔌 Serviço externo:** Agnes: grátis, com cota e fila lenta. Kling: gasta créditos da assinatura. ElevenLabs: voz opcional, pode cobrar por uso.

## O que vem no kit

Este kit serve para você fazer um comercial curto que emociona, com a sua história, usando a IA na produção sem fingir que ela sente. Para isso, você recebe:

**As peças principais**

- **[12 roteiros de comercial](kit/comerciais)**: trazem a pergunta no chat, cinco cenas, as falas e a frase final; você copia um e troca pela sua história.
- **[12 fichas de prompts prontos](kit/prompts/comerciais)**: mostram, cena a cena, o que colar no gerador de imagem e de vídeo, a narração e a ordem de montagem.
- **[Prompt de roteiro](kit/prompts/01-roteiro-comercial.md)**: guia a sua IA a escrever um comercial de 30 a 40 segundos, com abertura no chat, cinco cenas e frase final.
- **[Prompts de imagem e movimento](kit/prompts/02-imagem-e-movimento.md)**: ensinam a pedir cada cena, a manter o rosto parecido entre elas e a escolher o gerador de cada clipe.
- **[A IA vilã no seu projeto](kit/prompts/03-ia-vila-no-seu-projeto.md)**: ajuda a achar o que só o seu negócio entrega e testa se cada frase do anúncio é verdade.
- **[Prompts de coragem](kit/prompts/04-coragem-e-capacidade.md)**: ajudam na carta, na conversa difícil e no primeiro negócio; a IA pergunta e a história continua sua.
- **[6 prompts do que a IA não consegue](kit/prompts/05-o-que-a-ia-nao-consegue.md)**: separam o que é dado do que é vínculo, fazem perguntas e ajudam a contar a história que só você viveu.
- **[O programa que monta o comercial](kit/motor/comercial.py)**: lê o roteiro, chama cada etapa e junta cenas, voz, legenda e música num vídeo deitado ou em pé.

**O que vem junto**

- **[Geradores de cena, tela e música](kit/motor)**: pedem imagens à Agnes e clipes à Agnes ou ao Kling, desenham o chat e a frase final e criam um piano simples.
- **[Narração conferida](kit/motor/voz.py)**: gera a fala com a sua voz clonada, transcreve e refaz se ficar menos de 85% igual ao texto, em até três tentativas.
- **[Playbook, o passo a passo](PLAYBOOK.md)**: leva da pasta vazia ao vídeo pronto, com a conferência de cada passo, o custo medido e os erros comuns.
- **[Fontes da pesquisa](FONTES.md)**: reúne as matérias sobre marcas que usam a IA como vilã, para você conferir o que o guia afirma.

## Instalação técnica

Pré-requisitos (versões testadas), custo medido, a árvore de arquivos e cada passo com a sua conferência estão no [PLAYBOOK.md](PLAYBOOK.md). Resumo:

- Python 3 com `numpy`, `scipy`, `Pillow`; `ffmpeg`; fontes Montserrat ExtraBold e DejaVu Sans.
- Agnes: `AGNES_API_KEY=<SUA_CHAVE>` num `.env` na raiz (fora do git).
- Kling: CLI oficial `kling` logada na sua assinatura (`kling login`).
- Voz: [inemavox](https://github.com/inematds/inemavox) (Chatterbox + Whisper) com um wav da sua voz em `VOZ_REF`, ou as suas gravações em `obra/<id>/voz/`.
- Teste sem IA: `cd kit/motor && python3 trilha.py /tmp/m.wav --seg 30` (gera 30 s de trilha).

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
| 7b | **Kit barato (só imagens e voz, sem Kling):** pula o passo 5; cada cena vira imagem parada com movimento de câmera em código | `… --modo imagens [--formato 916] --folha` → `saida/<id>[-916]-imagens.mp4` | ⚙️ ffmpeg |
| 9 | Publicar (YouTube, Telegram) | `yt-pubx` / tópico no Telegram | ⚙️ |

Modo só imagens: custo de vídeo zero; o comercial de 39 s monta em ~25 s depois das imagens e da voz. Câmera por cena no spec: `"camera": "aproxima" | "afasta" | "lado" | "sobe"` (padrão: alterna).

Custo medido: Kling `v3_0_turbo` 720p = **8 créditos por segundo** (um clipe de 5 s = 40). Agnes: grátis, fila lenta.

## Licença
MIT. Os comerciais são originais; nenhuma marca, personagem ou trecho de comercial de terceiros é usado.
