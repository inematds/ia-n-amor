# O primeiro bilhete do Seu Antônio — prompts prontos

Série: B — A IA não é amor, mas pode ser a ponte · roteiro-fonte: `kit/comerciais/b3-bilhete.json`

Copie bloco por bloco. Imagem e movimento ficam em **inglês** (em português alguns geradores recusam).
Narração e textos de tela ficam em português.

## 1. Tela do chat (abre o comercial)

Digite: `me insina a escreve`

Narração: “Seu Antônio parou de estudar aos nove anos para trabalhar na roça.”

## 2. Personagens (gere primeiro, uma imagem por pessoa)

Use cada imagem como referência nas cenas em que a pessoa aparece (no máximo 2 por cena).

**antonio**
```
A Brazilian countryside man around seventy-eight, deeply tanned weathered skin, white short hair, white stubble, reading glasses, wearing a simple light blue button shirt. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

**neta**
```
A Brazilian young woman around twenty with long straight dark hair, wearing a denim jacket, expressive face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

## 3. Cenas

### Cena 1 · Kling (rosto e gesto) · referência: antonio

Imagem (primeiro quadro):
```
The old countryside man sitting at a simple wooden table in a rural house in the morning, a tablet propped up in front of him, carefully tracing letters with a pencil in a school notebook, concentrating, reading glasses, cool morning daylight from the window, three-quarter view. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
He looks at the tablet, then carefully writes a letter in the notebook with the pencil, concentrating.
```
Narração: “Setenta anos depois, ele pediu ajuda para uma inteligência artificial.”

### Cena 2 · Agnes (grátis)

Imagem (primeiro quadro):
```
Extreme close-up of an old rough tanned hand slowly writing shaky handwritten letters with a pencil in a lined school notebook, cool morning daylight, the letters are blurry and unreadable. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The rough hand slowly traces a letter with the pencil, very slow camera push in.
```
Narração: “Ela teve paciência para cada letra. Todo dia.”

### Cena 3 · Kling (rosto e gesto) · referência: antonio

Imagem (primeiro quadro):
```
The old countryside man holding his smartphone with both hands close to his face, typing slowly with one finger, proud small smile, reading glasses, rural house, cool daylight. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
He slowly types with one finger on the phone, presses send, and smiles proudly.
```
Narração: “Ontem, a neta recebeu uma mensagem escrita por ele.”

### Cena 4 · Kling (rosto e gesto) · referência: neta

Imagem (primeiro quadro):
```
The young woman sitting by the window of a city bus, reading a message on her phone, her eyes filling with tears, hand rising to her mouth, daylight, three-quarter view. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She reads the message, her eyes fill with tears, she covers her mouth with her hand and smiles while crying.
```
Narração: “Três palavras. Com erro de ortografia.”

### Cena 5 · Agnes (grátis) · referência: antonio, neta

Imagem (primeiro quadro):
```
The young woman hugging her old grandfather tightly on the porch of a simple rural house, he holds the school notebook in one hand, both smiling with eyes closed, green countryside behind, golden afternoon light with rim light. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
They hold each other in a warm hug, she rests her head on his shoulder, very slow camera push in.
```
Narração: “A inteligência artificial ensinou as letras. O que ele escreveu é dele.”

## 4. Cartela final

Texto na tela: **A IA ensina as letras.** O amor é seu.

Narração: “Aprenda a usar a inteligência artificial a seu favor. De graça, no inema ponto club.”

## 5. Montagem

Na ordem: chat → cenas → cartela. Dissolve de 0,5 s entre as partes, legenda com a frase inteira,
piano baixo por baixo da voz e volume final em −14 LUFS. No computador, `kit/motor/comercial.py` faz tudo;
no celular, o CapCut faz o mesmo à mão.

## Pedir para a IA escrever um parecido

```
Escreva um comercial de 30 segundos no mesmo formato deste: começa com alguém digitando no chat de IA “me insina a escreve”, depois 5 cenas curtas com uma frase de narração cada, e fecha com “A IA ensina as letras. O amor é seu.”. Troque a história por: [SUA HISTÓRIA]. Para cada cena, dê o prompt de imagem em inglês, o prompt de movimento em inglês e a frase da narração em português.
```
