# A onda — prompts prontos

Série: D — Adrenalina (abordagem a IA é a ponte) · só Agnes · roteiro-fonte: `kit/comerciais/d3-onda.json`

Copie bloco por bloco. Imagem e movimento ficam em **inglês** (em português alguns geradores recusam).
Narração e textos de tela ficam em português.

## 1. Tela do chat (abre o comercial)

Digite: `Monta um treino pra eu aprender a surfar com 60 anos?`

Narração: “Sessenta anos olhando o mar da areia.”

## 2. Personagens (gere primeiro, uma imagem por pessoa)

Use cada imagem como referência nas cenas em que a pessoa aparece (no máximo 2 por cena).

**surfista**
```
A Brazilian woman around sixty, short silver hair, tanned skin with smile lines, wearing a black long-sleeve wetsuit, warm determined face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

## 3. Cenas

### Cena 1 · Agnes (grátis) · referência: surfista

Imagem (primeiro quadro):
```
The woman doing a balance exercise standing on a wooden balance board in her living room in the early morning, a smartphone leaning on a shelf beside her, morning light from the window, three-quarter view, medium wide shot, the phone screen is not visible. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She balances on the board, wobbles, laughs and recovers her balance, slow camera push in.
```
Narração: “A inteligência artificial montou o treino, passo a passo.”

### Cena 2 · Agnes (grátis) · referência: surfista

Imagem (primeiro quadro):
```
The woman carrying a long white surfboard under her arm walking into the sea at sunrise on a Brazilian beach, seen from behind, wide shot, gentle waves, golden light on the water. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She walks into the gentle waves with the board, water splashing around her legs, camera follows behind her.
```
Narração: “Mas entrar no mar com medo foi ela.”

### Cena 3 · Agnes (grátis) · referência: surfista

Imagem (primeiro quadro):
```
Wide shot of a small gentle wave breaking on a Brazilian beach at sunrise, the silver-haired woman in a black long-sleeve wetsuit falling off a long white surfboard into the white water, spray glowing in golden light, seen from a distance. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The surfer falls into the wave with a big splash and the board pops up out of the water, slow camera pan.
```
Narração: “Cair dez vezes, e levantar onze.”

### Cena 4 · Agnes (grátis) · referência: surfista

Imagem (primeiro quadro):
```
The woman standing up on a longboard riding a small wave at sunrise, arms open for balance, smiling, wide side shot from the water, golden reflections on the wave. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She rises to her feet on the board and rides the wave smiling, camera pans alongside her.
```
Narração: “E ficar de pé, pela primeira vez.”

### Cena 5 · Agnes (grátis)

Imagem (primeiro quadro):
```
A wet white surfboard with a single fin standing upright stuck in the sand at sunrise, no wheels, a line of footprints leading from it to the sea, golden light, shallow depth of field, no people. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
Small waves wash over the footprints, very slow camera push in.
```
Narração: “A inteligência artificial não sente. Mas pode te dar o empurrão.”

## 4. Cartela final

Texto na tela: **A IA não sente.** Mas pode te dar o empurrão.

Narração: “Aprenda a usar a inteligência artificial a seu favor. De graça, no inema ponto club.”

## 5. Montagem

Na ordem: chat → cenas → cartela. Dissolve de 0,5 s entre as partes, legenda com a frase inteira,
piano baixo por baixo da voz e volume final em −14 LUFS. No computador, `kit/motor/comercial.py` faz tudo;
no celular, o CapCut faz o mesmo à mão.

## Pedir para a IA escrever um parecido

```
Escreva um comercial de 30 segundos no mesmo formato deste: começa com alguém digitando no chat de IA “Monta um treino pra eu aprender a surfar com 60 anos?”, depois 5 cenas curtas com uma frase de narração cada, e fecha com “A IA não sente. Mas pode te dar o empurrão.”. Troque a história por: [SUA HISTÓRIA]. Para cada cena, dê o prompt de imagem em inglês, o prompt de movimento em inglês e a frase da narração em português.
```
