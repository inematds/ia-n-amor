# Ciúme — prompts prontos

Série: C — Amor jovem (abordagem a IA é a ponte) · roteiro-fonte: `kit/comerciais/c3-ciume.json`

Copie bloco por bloco. Imagem e movimento ficam em **inglês** (em português alguns geradores recusam).
Narração e textos de tela ficam em português.

## 1. Tela do chat (abre o comercial)

Digite `Ele visualizou e não respondeu. É traição?`, apague tudo e digite `Me ajuda a dizer pra ele que tô com ciúme, sem brigar?`.

Narração: “Ciúme vira briga quando ninguém fala.”

## 2. Personagens (gere primeiro, uma imagem por pessoa)

Use cada imagem como referência nas cenas em que a pessoa aparece (no máximo 2 por cena).

**ela**
```
A Brazilian young woman around twenty, short wavy black bob haircut, light olive skin, wearing an oversized lilac sweatshirt, expressive eyes. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

**ele**
```
A Brazilian young man around twenty-one of East Asian descent, short straight black hair, wearing a dark blue flannel shirt, calm kind face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

## 3. Cenas

### Cena 1 · Kling (rosto e gesto) · referência: ela

Imagem (primeiro quadro):
```
The young woman lying in bed at two in the morning in a dark bedroom, her face lit by the cold glow of her smartphone, worried expression, three-quarter view, the phone screen is not visible. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She stares at the phone, locks it and turns over, then sighs and grabs it again, slow camera push in.
```
Narração: “Duas da manhã, e a cabeça inventando mil histórias.”

### Cena 2 · Kling (rosto e gesto) · referência: ela, ele

Imagem (primeiro quadro):
```
Morning on a wooden park bench under a big tree in a Brazilian city square, the young woman nervously shows her phone to the young man sitting beside her, he reads attentively, side view of both, medium shot, the phone screen is not visible. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
He reads the phone, his face softens, he looks up at her with a gentle smile, slow camera push in.
```
Narração: “A inteligência artificial não sente por você. Mas te ajudou a dizer sem acusar.”

### Cena 3 · Kling (rosto e gesto) · referência: ele

Imagem (primeiro quadro):
```
Outdoors in a sunny city park, the young man sitting on a wooden park bench under a big tree, explaining something with open gentle hands, slightly embarrassed smile, green trees and dappled morning sunlight behind him, three-quarter view, medium close-up. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
He laughs softly with relief, then explains with his hands and nods, slow camera push in.
```
Narração: “Ele estava no hospital, com a avó.”

### Cena 4 · Kling (rosto e gesto) · referência: ela, ele

Imagem (primeiro quadro):
```
The young couple hugging on the park bench, she rests her head on his shoulder with eyes closed, morning sunlight through the leaves, side view, medium shot. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She laughs with relief, wipes her eye and hugs him tightly, he holds her and rests his cheek on her hair, gentle slow camera orbit.
```
Narração: “Uma conversa no lugar de uma briga.”

### Cena 5 · Agnes (grátis)

Imagem (primeiro quadro):
```
Close-up of two paper cups of coffee and two smartphones lying face down side by side on a wooden park bench in the morning, leaf shadows moving on the wood, shallow depth of field. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
Leaf shadows move gently over the bench, steam rises from the coffee, very slow camera push in.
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
Escreva um comercial de 30 segundos no mesmo formato deste: começa com alguém digitando no chat de IA “Me ajuda a dizer pra ele que tô com ciúme, sem brigar?”, depois 5 cenas curtas com uma frase de narração cada, e fecha com “A IA não é amor. Mas pode ser a ponte.”. Troque a história por: [SUA HISTÓRIA]. Para cada cena, dê o prompt de imagem em inglês, o prompt de movimento em inglês e a frase da narração em português.
```
