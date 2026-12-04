# A confeitaria da Dona Cida — prompts prontos

Série: B — A IA não é amor, mas pode ser a ponte · roteiro-fonte: `kit/comerciais/b2-confeitaria.json`

Copie bloco por bloco. Imagem e movimento ficam em **inglês** (em português alguns geradores recusam).
Narração e textos de tela ficam em português.

## 1. Tela do chat (abre o comercial)

Digite: `Como eu começo a vender os meus bolos?`

Narração: “Trinta anos fazendo bolo para a festa dos outros.”

## 2. Personagens (gere primeiro, uma imagem por pessoa)

Use cada imagem como referência nas cenas em que a pessoa aparece (no máximo 2 por cena).

**cida**
```
A Brazilian woman around fifty-eight with short curly black hair with grey strands, warm brown skin, wearing a pink apron over a white blouse, kind confident face. Three-quarter view, medium close-up. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```

## 3. Cenas

### Cena 1 · Kling (rosto e gesto) · referência: cida

Imagem (primeiro quadro):
```
The woman in her small bright home kitchen carefully decorating a beautiful white birthday cake with pink flowers using a piping bag, focused and proud, three-quarter view, clean daylight. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She pipes a small pink flower on the cake with precision, then steps back and smiles at her work.
```
Narração: “Ela sempre teve o talento. Faltava saber por onde começar.”

### Cena 2 · Agnes (grátis)

Imagem (primeiro quadro):
```
Close-up of a woman's hands holding a smartphone over a kitchen counter, taking a photo of a beautiful decorated cake with pink flowers, the phone screen shows the photo of the cake, flour on the counter, bright daylight, nothing readable on the screen. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The hands steady the phone and take the photo, very slow camera push in.
```
Narração: “A inteligência artificial ajudou com o cardápio, o preço e a primeira postagem.”

### Cena 3 · Kling (rosto e gesto) · referência: cida

Imagem (primeiro quadro):
```
The woman sitting at her kitchen table looking at her smartphone, anxious, chin resting on her hand, cakes on the counter behind her, daylight, three-quarter view. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
The phone in her hand vibrates, she looks at the screen, her eyes widen and she covers her mouth with joy.
```
Narração: “Numa terça-feira, chegou o primeiro pedido.”

### Cena 4 · Kling (rosto e gesto) · referência: cida

Imagem (primeiro quadro):
```
At the front door of her simple house, the woman hands a white cake box to a young smiling female customer, both smiling, colorful street behind, sunny day, side view. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
She hands over the cake box, the customer takes it happily and thanks her, both laugh.
```
Narração: “Depois, o segundo. E o décimo.”

### Cena 5 · Agnes (grátis) · referência: cida

Imagem (primeiro quadro):
```
Wide shot of the woman in her busy small kitchen full of white cake boxes stacked and ready, she stands with arms crossed smiling proudly at them, bright morning light. Same person as in the reference image: same face, same age, same hair, same skin tone, same clothes. Cinematic film still from an emotional Brazilian TV commercial, shot on 35mm anamorphic lens, shallow depth of field, photorealistic natural skin texture, natural cinematic light, vivid but natural color, no text, no letters, no logos, exactly one of each person, natural anatomy.
```
Movimento (imagem → vídeo, 5 s, 720p, sem áudio):
```
Slow camera pull back revealing all the cake boxes while she smiles proudly.
```
Narração: “O bolo sempre foi dela. A inteligência artificial só abriu a porta.”

## 4. Cartela final

Texto na tela: **O talento é seu.** A IA só abre a porta.

Narração: “Aprenda a usar a inteligência artificial no seu negócio. De graça, no inema ponto club.”

## 5. Montagem

Na ordem: chat → cenas → cartela. Dissolve de 0,5 s entre as partes, legenda com a frase inteira,
piano baixo por baixo da voz e volume final em −14 LUFS. No computador, `kit/motor/comercial.py` faz tudo;
no celular, o CapCut faz o mesmo à mão.

## Pedir para a IA escrever um parecido

```
Escreva um comercial de 30 segundos no mesmo formato deste: começa com alguém digitando no chat de IA “Como eu começo a vender os meus bolos?”, depois 5 cenas curtas com uma frase de narração cada, e fecha com “O talento é seu. A IA só abre a porta.”. Troque a história por: [SUA HISTÓRIA]. Para cada cena, dê o prompt de imagem em inglês, o prompt de movimento em inglês e a frase da narração em português.
```
