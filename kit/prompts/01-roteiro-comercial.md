# 01 · Roteiro de comercial emocional de 30–40 s

Cole no Claude ou no ChatGPT. Troque o que está entre colchetes.

```
Você é roteirista de comercial de TV brasileiro. Escreva um comercial de 30 a 40 segundos,
narração em voz off (ninguém fala na cena), sobre [TEMA: ex. a receita da avó, o pai no jogo do filho].

Abordagem: [escolha uma]
  A) "A IA não sabe" — a IA sabe o dado (a receita, o placar, a hora do voo), mas não sabe o que a pessoa sente.
  B) "A IA não é amor, mas pode ser a ponte" — a IA ajudou alguém a fazer o que não tinha coragem
     ou capacidade de fazer; o mérito e o sentimento continuam da pessoa.

Estrutura obrigatória:
1. Abertura: uma pergunta digitada numa tela de chat de IA (até 50 caracteres), do jeito que uma
   pessoa comum digitaria (pode ter erro de digitação se fizer sentido para o personagem).
   + a 1ª fala da narração (até 10 palavras).
2. Cinco cenas. Para cada uma:
   - o que a câmera mostra (1 frase concreta: quem, onde, que gesto; luz do dia, chuva, aeroporto…)
   - a fala da narração (até 12 palavras, frase de gente, sem palavra difícil)
   - se tem rosto de pessoa (sim/não)
3. Fecho: duas linhas curtas para a cartela final (até 5 palavras cada) + a fala final.

Regras:
- Nada de "Imagine…", "Neste vídeo…". A 1ª frase já entrega o contraste.
- Imagens concretas e do dia a dia: mão, chuva, porta, bilhete, cheiro, abraço. Nada de robô ou holograma.
- Números por extenso na fala ("seis anos", não "6 anos").
- Não prometa o que a IA não faz. Não diga que a IA "sente" nada.
- Não use marca, personagem ou frase de comercial existente.
Devolva em JSON no formato do arquivo kit/comerciais/a1-receita.json.
```

## Por que funciona
- **Contraste concreto**: "sabe a medida da farinha" × "não sabe o cheiro da cozinha da vó". O dado é frio e exato; o sentimento é cheiro, chuva, mão.
- **A tela fria abre, a vida quente responde**: o espectador reconhece a própria pergunta digitada.
- **Fala curta, imagem longa**: a narração respira; a cena dura a fala + 1 segundo.
