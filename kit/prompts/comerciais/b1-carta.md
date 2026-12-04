# A carta para o pai — prompts prontos

Série: B — A IA não é amor, mas pode ser a ponte · roteiro-fonte: `kit/comerciais/b1-carta.json`

Copie bloco por bloco. Imagem e movimento ficam em **inglês** (em português alguns geradores recusam).
Narração e textos de tela ficam em português.

## 1. Tela do chat (abre o comercial)

Digite `Como eu digo pro meu pai que`, apague tudo e digite `Me ajuda a escrever uma carta pro meu pai?`.

Narração: “Vinte anos sem conseguir dizer.”

## 2. Personagens (gere primeiro, uma imagem por pessoa)

Use cada imagem como referência nas cenas em que a pessoa aparece (no máximo 2 por cena).

**filho**
```
A Brazilian man around forty-two with short dark hair going grey at the temples, light beard, wearing a navy blue sweater, tired gentle face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

**pai**
```
An elderly Brazilian man around seventy-five with white hair and a white mustache, weathered face, wearing a plaid flannel shirt. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

## 3. Cenas

### Cena 1 · Agnes (grátis)

Imagem (primeiro quadro):
```
Close-up of a man's hands writing a letter by hand with a blue pen on white paper at a kitchen table at night, a smartphone lying next to the paper with its screen glowing softly, a cup of coffee, cool moonlight from the window, the handwriting is blurred and unreadable. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The hand writes slowly on the paper, then pauses, very slow camera push in.
```
Narração: “A inteligência artificial não sentiu nada por você.”

### Cena 2 · Kling (rosto e gesto) · referência: filho

Imagem (primeiro quadro):
```
The man sitting at the kitchen table at night reading the handwritten letter in his hands, three-quarter profile, eyes wet, cool moonlight and a soft screen glow on his face. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
He reads the letter in silence, swallows, and wipes a tear from his eye with his thumb, slow camera push in.
```
Narração: “Ela só te ajudou a encontrar as palavras.”

### Cena 3 · Kling (rosto e gesto) · referência: filho

Imagem (primeiro quadro):
```
The man standing in front of the wooden door of a simple old house in a small Brazilian town on a sunny afternoon, holding a folded letter, nervous, seen from a three-quarter back angle, colorful facade. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
He takes a deep breath, hesitates, then knocks on the wooden door, handheld camera behind him.
```
Narração: “A coragem de bater na porta”

### Cena 4 · Kling (rosto e gesto) · referência: filho, pai

Imagem (primeiro quadro):
```
On the porch of a simple house on a sunny afternoon, the son reads the letter aloud while his elderly father sits in a chair listening, the father's eyes full of tears, side view of both. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The son reads the letter with a trembling voice, the elderly father listens and slowly lowers his head, moved, gentle camera move.
```
Narração: “e de ler em voz alta foi sua.”

### Cena 5 · Agnes (grátis) · referência: pai, filho

Imagem (primeiro quadro):
```
Close shot of the elderly father pulling his adult son into a tight hug on the porch, the father's wrinkled hand on the son's back holding the letter, father's eyes closed, sunny afternoon light. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The father hugs his son tightly and pats his back, slow camera push in on the hand holding the letter.
```
Narração: “A inteligência artificial não é amor. Mas pode ser a ponte.”

## 4. Cartela final

Texto na tela: **A IA não é amor.** Mas pode ser a ponte.

Narração: “Aprenda a usar a inteligência artificial a seu favor. De graça, no inema ponto club.”

## 5. Montagem

Na ordem: chat → cenas → cartela. Dissolve de 0,5 s entre as partes, legenda com a frase inteira,
piano baixo por baixo da voz e volume final em −14 LUFS. No computador, `kit/motor/comercial.py` faz tudo;
no celular, o CapCut faz o mesmo à mão.

## Pedir para a IA escrever um parecido

```
Escreva um comercial de 30 segundos no mesmo formato deste: começa com alguém digitando no chat de IA “Me ajuda a escrever uma carta pro meu pai?”, depois 5 cenas curtas com uma frase de narração cada, e fecha com “A IA não é amor. Mas pode ser a ponte.”. Troque a história por: [SUA HISTÓRIA]. Para cada cena, dê o prompt de imagem em inglês, o prompt de movimento em inglês e a frase da narração em português.
```
