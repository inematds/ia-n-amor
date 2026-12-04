# Progresso (só acrescentar)

| data/hora | checkpoint | commit | critério atingido? | tokens in/cached/out | compactações |
|---|---|---|---|---|---|

## 04/12/2026
- Piloto A1 pronto: saida/a1-receita.mp4 (30,2 s, 1920x1080, −14,8 LUFS, pico −0,8). Folha conferida: chat, 5 cenas, cartela ok. Defeito leve: c3 do Kling tem um corte de câmera no meio (multi-shot).
- Imagens dos 6 conferidas; refeitas A3 c5 (2x) e B1 c5 (personagem trocado).
- Vozes dos 6 conferidas por transcrição (≥ 85%).
- Trilha: gerada em código (trilha.py) — Freesound 403 + musica_v1 exige API.
- Kling até aqui: 2324,8 → 1612,8 (712 créditos, 17 clipes + teste). Falta B3 c1 (recusado por rate limit, sem cobrança).
- 6 comerciais prontos em saida/ (a1 30,2 · a2 30,0 · a3 31,2 · b1 36,3 · b2 35,0 · b3 35,8 s), todos −14,6 a −14,9 LUFS. Folhas conferidas.
  Corrigido: chat do B1 era cortado antes da pergunta redigitada (segmento do chat agora dura a digitação inteira).
  Defeito leve aceito: B2 c2 — selo vermelho pequeno na interface da câmera do celular (Agnes).
- Kling total: 760 créditos (2324,8 → 1564,8).
- Publicação: ESPERANDO aprovação do Nei no piloto (regra protótipo antes do lote).
- 2026-12-04 01:15 · repo público https://github.com/inematds/ia-n-amor (main) + Pages por workflow; /guia/, /guia/en/, /guia/es/ → 200. PLAYBOOK.md (passo 3 rodado do zero numa cópia limpa). README PT/EN/ES. Revisor independente em andamento.
- 2026-12-04 · guia no ar com correções de 2 revisores (notas 5 e 6, reprovados só pelos vídeos ainda não publicados); caminho só-celular; commit d1efb09. Falta: OK do Nei → publicar 6 vídeos → links no guia → revisor final.
- 2026-12-04 · piloto novo A1 (voz Ana ElevenLabs, manchete, trilha arco, J-cut, sidechain) → v3 msg 2227; 32,7 s, −14,1 LUFS, yuv420p. Amostras de voz ana/amanda/michele → v3 msgs 2224–2226. Aguarda escolha da voz + OK do piloto antes dos 11 restantes.
- 2026-12-04 · Nei: 'a ana não gostei; estou entre a amanda e a michele, a michele parece mais autêntica, a amanda meiga meio demais'; 'não vi no vídeo a música, ela é importante'. Música subida (musica_vol 2.6, sidechain suave). A1 Michele → v3 msg 2229, A1 Amanda → msg 2230.
- 2026-12-04 · Nei: 'a música ficou alta' → musica_vol 1.9 (meio-termo); A1 Michele msg 2231, Amanda msg 2232. Pergunta do Nei sobre trocar o CTA (2027 / 'aprenda IA sem perder o amor' / 'educação com valor e amor').
- 2026-12-04 04h · Nei: 'na metade, quando ela cheira o bolo, a música sobe muito' → trilha.nivelar() (rampa máx 4 dB + 1 na cartela); A1 Michele/Amanda remontados (antigos em obra/a1-receita-*/v1/) e reenviados ao v3. Aguarda OK/escolha da voz.
- 2026-12-04 · Nei: CTA 4 'pode ser incluído atrás sem voz, só a mensagem limpa' → final.cta '2027: aprenda IA sem perder o amor.' nos 12 specs; segmento cta.mp4 (3,8 s) sem voz. A1 Michele msg 2243, Amanda msg 2244. Música nivelada (−28,7 → −24,1 dB entre 1ª cena e clímax). Falta: escolha da voz.
- 04/12 04:58 · lote 16:9: A1–A3, B1–B3, C1–C3 prontos (folhas conferidas; Kling teve 'too many requests' e o retry resolveu). Faltam D1–D3 16:9 e os 12 em 9:16.
