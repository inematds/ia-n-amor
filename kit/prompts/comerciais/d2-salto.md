# O primeiro salto — prompts prontos

Série: D — Adrenalina (abordagem IA vilã) · só Agnes · roteiro-fonte: `kit/comerciais/d2-salto.json`

Copie bloco por bloco. Imagem e movimento ficam em **inglês** (em português alguns geradores recusam).
Narração e textos de tela ficam em português.

## 1. Tela do chat (abre o comercial)

Digite: `Qual a chance de um paraquedas não abrir?`

Narração: “A inteligência artificial sabe a chance de dar errado.”

## 2. Personagens (gere primeiro, uma imagem por pessoa)

Use cada imagem como referência nas cenas em que a pessoa aparece (no máximo 2 por cena).

**saltador**
```
A Brazilian man around fifty, shaved head, grey goatee, tanned skin, wearing a bright blue skydiving jumpsuit with goggles on his forehead, nervous but excited face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

## 3. Cenas

### Cena 1 · Agnes (grátis) · referência: saltador

Imagem (primeiro quadro):
```
Inside a small skydiving airplane, the man sitting next to the open side door with the wind blowing, green farmland far below, bright sunny day, three-quarter view, medium shot. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
Strong wind blows through the open door, he grips the edge of the door and takes a deep breath, camera shakes slightly.
```
Narração: “Mas não sabe o que é a porta abrindo a quatro mil metros.”

### Cena 2 · Agnes (grátis)

Imagem (primeiro quadro):
```
Very wide aerial shot of one tandem skydiving pair as a tiny distant silhouette in free fall high above green Brazilian farmland and a winding river, bright blue sky, scattered white clouds, faces not visible. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The tandem skydivers fall through the sky with arms spread, camera falls alongside them.
```
Narração: “Nem o grito que sai de cinquenta anos de medo.”

### Cena 3 · Agnes (grátis)

Imagem (primeiro quadro):
```
A colorful red and yellow parachute fully open against a bright blue sky, seen from below, sun flare at the edge, tiny figure hanging under it. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The parachute fills with air and swings gently, camera slowly tilts up toward it.
```
Narração: “Nem o silêncio quando o paraquedas abre.”

### Cena 4 · Agnes (grátis) · referência: saltador

Imagem (primeiro quadro):
```
The man kneeling on the grass of a landing field after the jump, laughing with both fists raised, colorful parachute fabric spread on the grass behind him, sunny afternoon, three-quarter view, medium wide shot. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
He laughs and raises both fists, then falls back onto the grass laughing, slow camera push in.
```
Narração: “Nem a vontade de ligar pra todo mundo.”

### Cena 5 · Agnes (grátis)

Imagem (primeiro quadro):
```
A pair of skydiving goggles lying on the grass next to folded colorful parachute fabric at golden hour, warm low sunlight, shallow depth of field. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The grass moves softly in the wind around the goggles, very slow camera push in.
```
Narração: “O risco, a inteligência artificial calcula. A coragem é sua.”

## 4. Cartela final

Texto na tela: **A IA não sente.** Quem vive é você.

Narração: “A inteligência artificial não sente. Quem vive é você.”

## 5. Montagem

Na ordem: chat → cenas → cartela. Dissolve de 0,5 s entre as partes, legenda com a frase inteira,
piano baixo por baixo da voz e volume final em −14 LUFS. No computador, `kit/motor/comercial.py` faz tudo;
no celular, o CapCut faz o mesmo à mão.

## Pedir para a IA escrever um parecido

```
Escreva um comercial de 30 segundos no mesmo formato deste: começa com alguém digitando no chat de IA “Qual a chance de um paraquedas não abrir?”, depois 5 cenas curtas com uma frase de narração cada, e fecha com “A IA não sente. Quem vive é você.”. Troque a história por: [SUA HISTÓRIA]. Para cada cena, dê o prompt de imagem em inglês, o prompt de movimento em inglês e a frase da narração em português.
```
