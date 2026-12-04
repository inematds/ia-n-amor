# O cume — prompts prontos

Série: D — Adrenalina (abordagem IA vilã) · só Agnes · roteiro-fonte: `kit/comerciais/d1-cume.json`

Copie bloco por bloco. Imagem e movimento ficam em **inglês** (em português alguns geradores recusam).
Narração e textos de tela ficam em português.

## 1. Tela do chat (abre o comercial)

Digite: `Quanto tempo leva pra subir o Pico da Bandeira?`

Narração: “A inteligência artificial sabe quanto tempo leva até o topo.”

## 2. Personagens (gere primeiro, uma imagem por pessoa)

Use cada imagem como referência nas cenas em que a pessoa aparece (no máximo 2 por cena).

**trilheira**
```
A Brazilian woman around thirty-five, brown hair in a single braid under a red knit beanie, light brown skin, wearing an orange down jacket and a small backpack, determined face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

## 3. Cenas

### Cena 1 · Agnes (grátis)

Imagem (primeiro quadro):
```
Low close-up of hiking boots stepping on a rocky mountain trail at night, lit only by the white beam of a headlamp, frost on the rocks, breath vapor in the cold air, Brazilian highlands. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The boots step forward on the frosty rocks, the headlamp beam shakes, camera follows low behind the boots.
```
Narração: “Mas não sabe o frio das quatro da manhã.”

### Cena 2 · Agnes (grátis) · referência: trilheira

Imagem (primeiro quadro):
```
The woman climbing a steep rocky trail in the dark before dawn with her headlamp on, seen from behind and slightly to the side, wide shot, stars and the first blue light of dawn above the mountains. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She climbs slowly, stops to catch her breath with her hands on her knees, then keeps going, handheld camera behind her.
```
Narração: “Nem as pernas tremendo no último trecho.”

### Cena 3 · Agnes (grátis) · referência: trilheira

Imagem (primeiro quadro):
```
The woman standing on the rocky summit at sunrise seen from behind, a sea of clouds below glowing orange and pink, the sun rising on the horizon, wide shot. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She slowly opens her arms wide as the sun rises over the sea of clouds, slow camera crane up.
```
Narração: “Nem o mar de nuvens quando o sol nasce.”

### Cena 4 · Agnes (grátis) · referência: trilheira

Imagem (primeiro quadro):
```
The woman sitting on a summit rock wrapped in her orange jacket, laughing and crying at the same time, warm sunrise light on her face, three-quarter view, medium shot, clouds behind her. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She wipes a tear with her glove and laughs, breathing deeply, slow camera push in.
```
Narração: “Nem o choro que vem sem pedir licença.”

### Cena 5 · Agnes (grátis)

Imagem (primeiro quadro):
```
Still life with no people: a red knit beanie and a steaming metal thermos cup resting on a summit rock, a sea of clouds below at sunrise, golden light, shallow depth of field, empty scene. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
Steam rises from the cup, the clouds drift slowly below, very slow camera push in.
```
Narração: “O tempo, a inteligência artificial calcula. O topo, só você sente.”

## 4. Cartela final

Texto na tela: **A IA não sente.** Quem vive é você.

Narração: “A inteligência artificial não sente. Quem vive é você.”

## 5. Montagem

Na ordem: chat → cenas → cartela. Dissolve de 0,5 s entre as partes, legenda com a frase inteira,
piano baixo por baixo da voz e volume final em −14 LUFS. No computador, `kit/motor/comercial.py` faz tudo;
no celular, o CapCut faz o mesmo à mão.

## Pedir para a IA escrever um parecido

```
Escreva um comercial de 30 segundos no mesmo formato deste: começa com alguém digitando no chat de IA “Quanto tempo leva pra subir o Pico da Bandeira?”, depois 5 cenas curtas com uma frase de narração cada, e fecha com “A IA não sente. Quem vive é você.”. Troque a história por: [SUA HISTÓRIA]. Para cada cena, dê o prompt de imagem em inglês, o prompt de movimento em inglês e a frase da narração em português.
```
