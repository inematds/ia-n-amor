# A arquibancada — prompts prontos

Série: A — A IA não sabe (abordagem IA vilã) · roteiro-fonte: `kit/comerciais/a2-arquibancada.json`

Copie bloco por bloco. Imagem e movimento ficam em **inglês** (em português alguns geradores recusam).
Narração e textos de tela ficam em português.

## 1. Tela do chat (abre o comercial)

Digite: `Quantos gols meu filho fez nesta temporada?`

Narração: “A inteligência artificial sabe quantos gols o seu filho fez.”

## 2. Personagens (gere primeiro, uma imagem por pessoa)

Use cada imagem como referência nas cenas em que a pessoa aparece (no máximo 2 por cena).

**pai**
```
A Brazilian man around forty, short black hair, light stubble, wearing a dark green rain jacket, expressive face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

**filho**
```
A ten-year-old Brazilian boy with short curly dark hair, wearing a yellow football jersey and black shorts. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

## 3. Cenas

### Cena 1 · Agnes (grátis)

Imagem (primeiro quadro):
```
Low angle close-up of a child's muddy football boots on wet grass of a simple community football field, heavy rain falling, a football rolling past, evening floodlights reflecting on puddles. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The ball rolls past the boots, raindrops splash in the puddles, slow camera push in.
```
Narração: “Sabe o placar de cada jogo da temporada.”

### Cena 2 · Kling (rosto e gesto) · referência: filho

Imagem (primeiro quadro):
```
The ten-year-old boy running with the ball on a muddy community football field under heavy rain at dusk, soaked jersey, determined face, floodlights behind him, side tracking shot. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The boy dribbles the ball forward through the rain and mud, splashing water, camera tracks alongside him.
```
Narração: “Mas ela não sabe o que é gritar o nome do seu filho”

### Cena 3 · Kling (rosto e gesto) · referência: pai

Imagem (primeiro quadro):
```
The father standing alone in empty concrete bleachers in the heavy rain, no umbrella, soaked, arms raised, shouting with joy and pride, floodlights at dusk, three-quarter view. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The father shouts and cheers with both arms up, rain pouring on him, slow camera push in.
```
Narração: “debaixo de chuva, numa arquibancada vazia.”

### Cena 4 · Kling (rosto e gesto) · referência: pai, filho

Imagem (primeiro quadro):
```
After the match on the muddy field in the rain, the father kneels and hugs the sad soaked boy, father smiling with eyes closed, floodlights, side view. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The father pulls the sad boy into a tight hug and gently pats his back, the boy hugs him back, rain falling.
```
Narração: “Nem o abraço molhado depois do jogo perdido.”

### Cena 5 · Agnes (grátis)

Imagem (primeiro quadro):
```
Two pairs of muddy shoes side by side drying on the doorstep of a simple Brazilian house at night, a pair of adult sneakers and a pair of child football boots, warm light coming from inside the open door, rain on the street behind. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
Very slow camera push in on the two pairs of shoes, light rain in the background.
```
Narração: “O placar, ela guarda. O abraço, só você dá.”

## 4. Cartela final

Texto na tela: **A IA não é amor.** Quem ama é você.

Narração: “A inteligência artificial não é amor. Quem ama é você.”

## 5. Montagem

Na ordem: chat → cenas → cartela. Dissolve de 0,5 s entre as partes, legenda com a frase inteira,
piano baixo por baixo da voz e volume final em −14 LUFS. No computador, `kit/motor/comercial.py` faz tudo;
no celular, o CapCut faz o mesmo à mão.

## Pedir para a IA escrever um parecido

```
Escreva um comercial de 30 segundos no mesmo formato deste: começa com alguém digitando no chat de IA “Quantos gols meu filho fez nesta temporada?”, depois 5 cenas curtas com uma frase de narração cada, e fecha com “A IA não é amor. Quem ama é você.”. Troque a história por: [SUA HISTÓRIA]. Para cada cena, dê o prompt de imagem em inglês, o prompt de movimento em inglês e a frase da narração em português.
```
