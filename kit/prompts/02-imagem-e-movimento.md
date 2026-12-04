# 02 · Prompts de imagem (quadro-chave) e de movimento (Kling / Agnes)

## Imagem do quadro-chave (Agnes, Kling image, Nano Banana, GPT-Image…)

Sempre em **inglês** (na Agnes, prompt em português cai no filtro e volta erro 400).

```
[CENA: quem + onde + gesto + luz], [enquadramento: close-up / medium shot / wide shot], three-quarter view.
Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens,
shallow depth of field, photorealistic natural skin texture, natural cinematic light,
vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

Exemplo que funcionou de primeira:
> A warm sunny Sunday morning kitchen in a simple Brazilian house, a grandmother in her seventies with grey hair tied back, seen in three-quarter profile, laughing while a seven-year-old granddaughter licks cake batter from a wooden spoon, flour on the table, morning daylight through the window…

### Mesmo rosto em várias cenas
1. Gere primeiro a **âncora** do personagem (rosto, idade, cabelo, roupa) em três-quartos.
2. Nas cenas, passe a âncora como referência (no máximo 2 referências por imagem) e acrescente:
   `Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes.`

### O que evitar (medido)
| Evite | Por quê | Faça |
|---|---|---|
| Pose de frente, simétrica | duplica cabeça/mão | três-quartos ou perfil |
| "no two heads" | a negação vira atrator | "exactly one of each person" |
| Texto na imagem (placa, carta, tela) | sai letra torta | "unreadable / blurred", e ponha o texto em código depois |
| 3+ referências | a imagem degrada | 1–2 âncoras; cena de grupo = âncora de grupo |
| Luz amarela de abajur em tudo | fica tudo igual, "retrô" | varie: manhã fria, chuva azul, aeroporto branco |

## Movimento (o vídeo a partir do quadro)

Um gesto + uma câmera, em inglês, presente contínuo:

```
[Quem] [faz o gesto principal], [reação], [câmera: slow push in / camera tracks alongside / slow orbit / handheld].
```

Exemplos:
- `The father shouts and cheers with both arms up, rain pouring on him, slow camera push in.`
- `She reads the message, her eyes fill with tears, she covers her mouth with her hand and smiles while crying.`
- `The rough hand slowly traces a letter with the pencil, very slow camera push in.`

### Qual motor para qual cena
| Cena | Motor | Por quê |
|---|---|---|
| Rosto com emoção, gesto entre pessoas (abraço, choro, grito) | **Kling** `kling-video-v3_0_turbo`, 720p | rosto estável, gesto natural; custa ~8 créditos/s |
| Objeto, mão, detalhe, paisagem | **Agnes** `agnes-video-2.5-flash` | grátis; fila lenta (até ~25 min) e rosto menos estável |
| Texto de tela (chat, cartela) | **código** (`graficos.py`) | letra exata, custo zero |
