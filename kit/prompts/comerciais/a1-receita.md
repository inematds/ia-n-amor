# A receita da vó — prompts prontos

Série: A — A IA não sabe (abordagem IA vilã) · roteiro-fonte: `kit/comerciais/a1-receita.json`

Copie bloco por bloco. Imagem e movimento ficam em **inglês** (em português alguns geradores recusam).
Narração e textos de tela ficam em português.

## 1. Tela do chat (abre o comercial)

Digite: `Qual a receita do bolo de fubá da minha vó?`

Narração: “A inteligência artificial sabe a receita do bolo de fubá.”

## 2. Personagens (gere primeiro, uma imagem por pessoa)

Use cada imagem como referência nas cenas em que a pessoa aparece (no máximo 2 por cena).

**vo**
```
A Brazilian grandmother in her seventies with grey hair tied in a bun, warm wrinkled face, light cotton blouse and a floral apron. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

**neta_adulta**
```
A Brazilian woman in her early thirties with long dark wavy hair, simple t-shirt, kind face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

## 3. Cenas

### Cena 1 · Agnes (grátis)

Imagem (primeiro quadro):
```
Extreme close-up of an old woman's wrinkled hands pouring yellow cornmeal from a cup into a white enamel bowl on a wooden table, a beam of morning sunlight with floating flour dust, simple Brazilian kitchen. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
Slow camera push in, cornmeal pouring and flour dust floating in the sunbeam, gentle natural motion.
```
Narração: “Sabe a medida da farinha e o tempo do forno.”

### Cena 2 · Kling (rosto e gesto)

Imagem (primeiro quadro):
```
(reaproveitada do teste) Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
(reaproveitado do teste)
```
Narração: “Mas a inteligência artificial não sabe o cheiro da cozinha da vó num domingo de manhã.”

### Cena 3 · Kling (rosto e gesto) · referência: vo

Imagem (primeiro quadro):
```
Close shot from the side: a seven-year-old Brazilian girl's small finger sneaking into a bowl of yellow cake batter while the grandmother pretends to scold her, both laughing, sunny kitchen, morning daylight. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The little girl quickly dips her finger in the batter and licks it, the grandmother playfully taps her hand and laughs, slight handheld camera.
```
Narração: “Nem a mão pequena roubando a massa da tigela.”

### Cena 4 · Agnes (grátis)

Imagem (primeiro quadro):
```
Close-up of an old worn handwritten recipe notebook lying open on a wooden kitchen table, pages stained with use, a faded old photograph of a smiling young woman tucked between the pages, soft daylight, the handwriting is blurred and unreadable. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
Very slow camera push in toward the old photograph, a light breeze slightly lifts the page corner.
```
Narração: “A inteligência artificial guarda a receita.”

### Cena 5 · Kling (rosto e gesto) · referência: neta_adulta

Imagem (primeiro quadro):
```
The adult granddaughter alone in the same simple kitchen years later, three-quarter profile, holding the old recipe notebook against her chest beside a freshly baked cornmeal cake, smiling with teary eyes, morning daylight through the window. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She closes her eyes, breathes in the smell of the cake and smiles with tears, slow camera push in.
```
Narração: “Quem guarda a vó é você.”

## 4. Cartela final

Texto na tela: **A IA não é amor.** Quem ama é você.

Narração: “A inteligência artificial não é amor. Quem ama é você.”

## 5. Montagem

Na ordem: chat → cenas → cartela. Dissolve de 0,5 s entre as partes, legenda com a frase inteira,
piano baixo por baixo da voz e volume final em −14 LUFS. No computador, `kit/motor/comercial.py` faz tudo;
no celular, o CapCut faz o mesmo à mão.

## Pedir para a IA escrever um parecido

```
Escreva um comercial de 30 segundos no mesmo formato deste: começa com alguém digitando no chat de IA “Qual a receita do bolo de fubá da minha vó?”, depois 5 cenas curtas com uma frase de narração cada, e fecha com “A IA não é amor. Quem ama é você.”. Troque a história por: [SUA HISTÓRIA]. Para cada cena, dê o prompt de imagem em inglês, o prompt de movimento em inglês e a frase da narração em português.
```
