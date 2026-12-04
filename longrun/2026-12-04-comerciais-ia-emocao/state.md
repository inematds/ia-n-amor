# Estado — atualizado 2026-12-04 01:20

## Funciona
- 6 comerciais em saida/*.mp4 (30–36 s, 1920x1080, −14.6 a −14.9 LUFS), folhas em obra/<id>/folha.jpg conferidas.
- Kit: kit/motor/{agnes,kling,voz,graficos,trilha,comercial}.py, kit/comerciais/*.json (6), kit/prompts/01–04, README PT, FONTES.md, FALHAS.md.
- Guia: assets prontos em guia/assets (banners PT/EN/ES, grade, quem-*, partes, thumbs, hero = cena do aeroporto). Capa em capa/capa.png (arte genérica de robô; trocar se o Nei reprovar).
- Corpo do guia PT em obra/guia-corpo.html; CSS/JS da referência em obra/guia-css.txt / guia-js.txt.

## Falta
- Revisor independente do guia (em andamento); depois registrar nota. Publicação dos vídeos aguarda o OK do Nei.
- Publicar (YouTube lives1,3,4,7,11,12 + Telegram INEMA.TDS/INEMA.NCIA) SÓ depois do OK do Nei ao piloto (pergunta pendente).

## Como retomar (comandos exatos)
```
cd ~/projetos/ia-n-amor
python3 kit/motor/comercial.py kit/comerciais/a1-receita.json --ate montar
```

## 04/12 04h — ponto atual
- Último: música nivelada e A1 Michele/Amanda reenviados ao v3. Esperando o Nei: OK do piloto, voz (Michele x Amanda) e CTA. Depois: os outros 11 e publicação.
