# Não correspondido — prompts prontos

Série: C — Amor jovem (abordagem IA vilã) · roteiro-fonte: `kit/comerciais/c2-nao-correspondido.json`

Copie bloco por bloco. Imagem e movimento ficam em **inglês** (em português alguns geradores recusam).
Narração e textos de tela ficam em português.

## 1. Tela do chat (abre o comercial)

Digite: `Escreve uma mensagem perfeita pra ela gostar de mim`

Narração: “A inteligência artificial escreve a mensagem perfeita.”

## 2. Personagens (gere primeiro, uma imagem por pessoa)

Use cada imagem como referência nas cenas em que a pessoa aparece (no máximo 2 por cena).

**ele**
```
A Brazilian young man around nineteen, short black hair with a low fade, dark skin, wearing a grey hoodie, gentle nervous face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

**ela**
```
A Brazilian young woman around nineteen, straight light brown hair in a ponytail, light skin, wearing a green jacket and a backpack, kind face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

**amigo**
```
A Brazilian young man around nineteen, curly reddish-brown hair, freckles, wearing a black t-shirt, cheerful open face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

## 3. Cenas

### Cena 1 · Kling (rosto e gesto) · referência: ele

Imagem (primeiro quadro):
```
The young man sitting on the edge of his bed at night holding a smartphone, the screen glow lighting his face, thumb hovering over the screen, cool blue night light from the window, three-quarter view, the phone screen is not visible. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
He reads the screen, hesitates, slowly shakes his head, deletes the message and puts the phone down with a deep breath, slow camera push in.
```
Narração: “Ele apagou. Quis dizer com a própria voz.”

### Cena 2 · Kling (rosto e gesto) · referência: ele, ela

Imagem (primeiro quadro):
```
In front of a university entrance on a sunny afternoon, the young man talking to the young woman, she holds the strap of her backpack and smiles kindly but sadly, side view of both, medium shot, other students blurred in the background. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She gently shakes her head and touches his arm with a kind, sad smile, he nods and looks down, slow camera push in.
```
Narração: “Mas nenhuma palavra faz alguém sentir o que não sente.”

### Cena 3 · Kling (rosto e gesto) · referência: ele

Imagem (primeiro quadro):
```
The young man riding a bicycle alone along an empty road beside a lake at sunset, wide side shot, golden light, long shadows, calm water. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
He pedals slowly, then stops pedaling and coasts, looking at the horizon, camera tracks alongside him.
```
Narração: “Dói. E doer faz parte de ter coragem.”

### Cena 4 · Kling (rosto e gesto) · referência: ele, amigo

Imagem (primeiro quadro):
```
At dusk the young man arrives with his bicycle at the gate of a simple Brazilian house where his friend is sitting on the curb waiting with two popsicles, warm street lamp light, three-quarter view, medium wide shot. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The friend stands up, hands him a popsicle and puts an arm around his shoulders, the young man gives a small smile, gentle camera push in.
```
Narração: “Ainda bem que tem quem fique.”

### Cena 5 · Agnes (grátis)

Imagem (primeiro quadro):
```
Close-up of a bicycle leaning on a low painted wall of a Brazilian street at dusk, two popsicle sticks resting on top of the wall, warm street lamp light, shallow depth of field. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
Very slow camera push in, a moth circles the street lamp, warm evening light.
```
Narração: “A mensagem, a inteligência artificial escreve. A coragem é sua.”

## 4. Cartela final

Texto na tela: **A IA não é amor.** Quem ama é você.

Narração: “A inteligência artificial não é amor. Quem ama é você.”

## 5. Montagem

Na ordem: chat → cenas → cartela. Dissolve de 0,5 s entre as partes, legenda com a frase inteira,
piano baixo por baixo da voz e volume final em −14 LUFS. No computador, `kit/motor/comercial.py` faz tudo;
no celular, o CapCut faz o mesmo à mão.

## Pedir para a IA escrever um parecido

```
Escreva um comercial de 30 segundos no mesmo formato deste: começa com alguém digitando no chat de IA “Escreve uma mensagem perfeita pra ela gostar de mim”, depois 5 cenas curtas com uma frase de narração cada, e fecha com “A IA não é amor. Quem ama é você.”. Troque a história por: [SUA HISTÓRIA]. Para cada cena, dê o prompt de imagem em inglês, o prompt de movimento em inglês e a frase da narração em português.
```
