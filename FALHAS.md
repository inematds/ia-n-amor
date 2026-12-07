# FALHAS — ia-n-amor

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 07/12 | lote 9:16 no Kling via systemd-run: 'kling' não achado (PATH do systemd sem ~/.npm-global/bin) | --setenv=PATH no systemd-run | infra |
| 06/12/2026 | Fila do YouTube tratava o limite diário de envios do canal ("exceeded the number of videos") como erro comum e tentava os outros 14 vídeos; unit do timer com `Environment=CANAIS=lives11 lives12` sem aspas passava só o lives11 | reconhecer o limite e pular só aquele canal no dia; aspas no Environment | infra |
| 04/12/2026 | Loop de publicação no YouTube pulava vídeos ('arquivo não encontrado: 2-confeitaria.mp4'): o yt-pubx dentro do `while read` comia o stdin do arquivo de planos | `</dev/null` na chamada do yt-pubx (obra/yt-publica3.sh) | infra |
| 04/12/2026 | Agnes vídeo: cota grátis do dia acabou no meio do lote (HTTP 429 'quota', 1 pedido/5 min); 3 vídeos D falharam | fila entre processos em agnes.clipe (lock + carimbo, 305 s) e não desistir em 429 de cota | infra |
| 04/12/2026 | Música subia demais na 2ª metade (cena do bolo): cordas, tambor, troca de tom e ganho se somavam (~14 dB) | `trilha.nivelar()`: cena muda por timbre; 1ª → última cena sobe no máx. 4 dB, cartela +1 | prompt |
| 04/12/2026 | Os 6 MP4 saíram yuv444p (High 4:4:4): "vídeo não compatível" no celular/Telegram; e foram como documento | `format=yuv420p` depois do `ass` + `-pix_fmt yuv420p`; reenviar com sendVideo | infra |
| 04/12/2026 | Agnes vídeo (keyframe) recusou 16 pedidos: HTTP 400 "keyframe mode cannot set aspect_ratio" | tirar `aspect_ratio` do corpo (a proporção segue a imagem) | infra (API mudou) |
| 04/12/2026 | Voz: "A IA" no começo/meio da frase saiu "Aía"/"aí" ("Mas aí não sabe") | começo de frase → "A inteligência artificial"; meio → "ela" | prompt |
| 04/12/2026 | Conferência da voz reprovava fala certa ("vó"→"avó", "vinte"→"20") | normalizar: tabela de equivalências + número para extenso | prompt |
| 04/12/2026 | B1: tela do chat cortada antes da pergunta redigitada (segmento durava só a fala) | duração do chat = max(fala, animação) | prompt |
