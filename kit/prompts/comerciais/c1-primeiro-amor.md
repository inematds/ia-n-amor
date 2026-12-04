# O primeiro amor — prompts prontos

Série: C — Amor jovem (abordagem IA vilã) · roteiro-fonte: `kit/comerciais/c1-primeiro-amor.json`

Copie bloco por bloco. Imagem e movimento ficam em **inglês** (em português alguns geradores recusam).
Narração e textos de tela ficam em português.

## 1. Tela do chat (abre o comercial)

Digite: `Como saber se ela gosta de mim?`

Narração: “A inteligência artificial te dá dez sinais de que ela gosta de você.”

## 2. Personagens (gere primeiro, uma imagem por pessoa)

Use cada imagem como referência nas cenas em que a pessoa aparece (no máximo 2 por cena).

**ele**
```
A Brazilian young man around twenty, wavy dark brown hair, light brown skin, wearing a denim jacket over a white t-shirt, shy gentle face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

**ela**
```
A Brazilian young woman around twenty, long curly black hair, dark brown skin, wearing a mustard yellow cardigan over a white top, bright expressive eyes. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

## 3. Cenas

### Cena 1 · Kling (rosto e gesto) · referência: ele, ela

Imagem (primeiro quadro):
```
Inside a city bus at golden hour, the young man and the young woman sitting side by side, their hands resting on the seat between them almost touching, both looking ahead pretending not to notice, warm sunset light through the window, side view, medium shot. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
Their little fingers slowly touch on the seat, both hold their breath and look away trying not to smile, the bus gently sways, slow camera push in.
```
Narração: “Mas não sabe o frio na barriga quando as mãos se encostam.”

### Cena 2 · Kling (rosto e gesto) · referência: ele, ela

Imagem (primeiro quadro):
```
The young couple walking slowly side by side on a quiet tree-lined street of a Brazilian neighborhood at dusk, she laughs at something he says, street lamps turning on, three-quarter front view, wide shot. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
They walk slowly, she laughs and playfully bumps his shoulder, he smiles shyly, camera tracks backwards in front of them.
```
Narração: “Nem o caminho mais longo pra casa, só pra durar mais.”

### Cena 3 · Kling (rosto e gesto) · referência: ela

Imagem (primeiro quadro):
```
The young woman at the iron gate of a simple Brazilian house at night, turning back over her shoulder to look at someone off-screen, shy smile, warm porch light, three-quarter view, medium shot. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She opens the gate, stops, turns back and smiles shyly, then waves goodbye with a small hand gesture, slow camera push in.
```
Narração: “O tchau que demora pra virar tchau.”

### Cena 4 · Kling (rosto e gesto) · referência: ele

Imagem (primeiro quadro):
```
The young man the next morning sitting at a desk in a bright university classroom, smiling to himself and unable to hide it, chin resting on his hand, morning daylight from big windows, other students blurred in the background, three-quarter view. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
He tries to hold back a smile, fails and grins, then hides his face behind his hand, slow camera push in.
```
Narração: “Nem o sorriso que você não consegue esconder no outro dia.”

### Cena 5 · Agnes (grátis)

Imagem (primeiro quadro):
```
Close-up of two used bus tickets and a small dried yellow flower tucked between the pages of an open notebook on a wooden desk, soft morning light, shallow depth of field, the notebook writing is blurred and unreadable. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
A light breeze gently lifts the page and the little flower, very slow camera push in.
```
Narração: “Os sinais, a inteligência artificial lista. O frio na barriga é só seu.”

## 4. Cartela final

Texto na tela: **A IA não é amor.** Quem ama é você.

Narração: “A inteligência artificial não é amor. Quem ama é você.”

## 5. Montagem

Na ordem: chat → cenas → cartela. Dissolve de 0,5 s entre as partes, legenda com a frase inteira,
piano baixo por baixo da voz e volume final em −14 LUFS. No computador, `kit/motor/comercial.py` faz tudo;
no celular, o CapCut faz o mesmo à mão.

## Pedir para a IA escrever um parecido

```
Escreva um comercial de 30 segundos no mesmo formato deste: começa com alguém digitando no chat de IA “Como saber se ela gosta de mim?”, depois 5 cenas curtas com uma frase de narração cada, e fecha com “A IA não é amor. Quem ama é você.”. Troque a história por: [SUA HISTÓRIA]. Para cada cena, dê o prompt de imagem em inglês, o prompt de movimento em inglês e a frase da narração em português.
```
