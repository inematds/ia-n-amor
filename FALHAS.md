# FALHAS — ia-n-amor

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 04/12/2026 | Agnes vídeo (keyframe) recusou 16 pedidos: HTTP 400 "keyframe mode cannot set aspect_ratio" | tirar `aspect_ratio` do corpo (a proporção segue a imagem) | infra (API mudou) |
| 04/12/2026 | Voz: "A IA" no começo/meio da frase saiu "Aía"/"aí" ("Mas aí não sabe") | começo de frase → "A inteligência artificial"; meio → "ela" | prompt |
| 04/12/2026 | Conferência da voz reprovava fala certa ("vó"→"avó", "vinte"→"20") | normalizar: tabela de equivalências + número para extenso | prompt |
| 04/12/2026 | B1: tela do chat cortada antes da pergunta redigitada (segmento durava só a fala) | duração do chat = max(fala, animação) | prompt |
