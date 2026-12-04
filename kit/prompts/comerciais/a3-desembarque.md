# O desembarque — prompts prontos

Série: A — A IA não sabe (abordagem IA vilã) · roteiro-fonte: `kit/comerciais/a3-desembarque.json`

Copie bloco por bloco. Imagem e movimento ficam em **inglês** (em português alguns geradores recusam).
Narração e textos de tela ficam em português.

## 1. Tela do chat (abre o comercial)

Digite: `Que horas pousa o voo que vem de Lisboa?`

Narração: “A inteligência artificial sabe a hora exata que o avião pousa.”

## 2. Personagens (gere primeiro, uma imagem por pessoa)

Use cada imagem como referência nas cenas em que a pessoa aparece (no máximo 2 por cena).

**mae**
```
A Brazilian woman in her mid fifties, shoulder-length dark hair with some grey, wearing a red cardigan, anxious hopeful face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

**filho**
```
A Brazilian man around thirty with short dark hair and a short beard, wearing a beige jacket and carrying a backpack. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

## 3. Cenas

### Cena 1 · Agnes (grátis)

Imagem (primeiro quadro):
```
Inside a modern airport arrivals hall at dusk, through the huge glass window an airplane is landing on the runway with its lights on, blurred people waiting in the foreground, cool blue evening light. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The airplane touches down on the runway in the background, people move softly in the foreground, slow camera pan.
```
Narração: “Sabe o portão, a esteira e até o atraso.”

### Cena 2 · Kling (rosto e gesto) · referência: mae

Imagem (primeiro quadro):
```
The mother standing at the arrivals barrier of a bright airport, holding a folded piece of cardboard against her chest with both hands, the blank back of the cardboard facing the camera, looking anxiously toward the doors, three-quarter view. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She grips the cardboard tighter, breathes nervously and rises on her toes to look toward the arrival doors.
```
Narração: “Mas ela não sabe o que é esperar seis anos por um abraço.”

### Cena 3 · Kling (rosto e gesto) · referência: filho

Imagem (primeiro quadro):
```
The automatic sliding doors of the airport arrivals open and the son walks out with a backpack, he stops as he sees someone, emotional smile, bright airport light, medium shot. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The son walks through the opening doors, stops, his face breaks into an emotional smile and he starts to run forward.
```
Narração: “Nem o coração disparando quando a porta abre.”

### Cena 4 · Kling (rosto e gesto) · referência: mae, filho

Imagem (primeiro quadro):
```
The mother and the son hugging tightly in the airport arrivals hall, the mother crying with joy, her eyes closed, his face on her shoulder, people blurred around them, side view. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
They hold each other tightly and sway slightly, the mother cries and laughs, slow camera orbit around them.
```
Narração: “A inteligência artificial te diz quando ele chega.”

### Cena 5 · Agnes (grátis) · referência: mae, filho

Imagem (primeiro quadro):
```
Medium close-up side view in a bright airport hall: the mother in the red cardigan facing her adult son, her two hands gently cupping his bearded cheeks, both smiling with tears in their eyes, foreheads almost touching, people blurred behind. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The mother's hands gently caress the son's face, very slow camera push in.
```
Narração: “O que você sente quando ele chega, ela nunca vai saber.”

## 4. Cartela final

Texto na tela: **A IA não é amor.** Quem ama é você.

Narração: “A inteligência artificial não é amor. Quem ama é você.”

## 5. Montagem

Na ordem: chat → cenas → cartela. Dissolve de 0,5 s entre as partes, legenda com a frase inteira,
piano baixo por baixo da voz e volume final em −14 LUFS. No computador, `kit/motor/comercial.py` faz tudo;
no celular, o CapCut faz o mesmo à mão.

## Pedir para a IA escrever um parecido

```
Escreva um comercial de 30 segundos no mesmo formato deste: começa com alguém digitando no chat de IA “Que horas pousa o voo que vem de Lisboa?”, depois 5 cenas curtas com uma frase de narração cada, e fecha com “A IA não é amor. Quem ama é você.”. Troque a história por: [SUA HISTÓRIA]. Para cada cena, dê o prompt de imagem em inglês, o prompt de movimento em inglês e a frase da narração em português.
```
