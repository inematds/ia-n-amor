#!/usr/bin/env python3
"""Clipes 9:16 dos comerciais pela Magnific (kling-25, 5 s, 720p, 140 créditos/clipe).
Nei, 07/12/2026: "aprovo magnific kling-25 para os 40 clipes" (o Kling da conta acabou o saldo).

O agente faz as chamadas MCP; este script cuida do disco:
  plano                      -> JSON com os clipes que faltam (id, cena, imagem, prompt, destino)
  upload <img> <putUrl>      -> PUT do PNG na URL pré-assinada (depois: creations_finalize_upload)
  baixa <dest> <url> [ident] -> baixa o MP4 para obra/<id>/v916k/clip/<cena>.mp4 e anota no log
Depois: python3 kit/motor/comercial.py kit/comerciais/<id>.json --formato 916 --motor916 kling --folha
(pula os clipes já baixados e monta saida/<id>-916-kling.mp4).
"""
import json, sys, time, urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
IDS = 'a2-arquibancada a3-desembarque b1-carta b2-confeitaria b3-bilhete d1-cume d2-salto d3-onda'.split()
LOG = RAIZ / 'obra' / 'logs' / 'magnific-k916.jsonl'


def plano():
    out = []
    for i in IDS:
        s = json.loads((RAIZ / 'kit' / 'comerciais' / f'{i}.json').read_text())
        for c in s['cenas']:
            dest = RAIZ / 'obra' / i / 'v916k' / 'clip' / f"{c['id']}.mp4"
            if not dest.exists():
                out.append({'id': i, 'cena': c['id'], 'img': str(RAIZ / 'obra' / i / 'v916' / 'img' / f"{c['id']}.png"),
                            'prompt': c['mov'], 'dest': str(dest)})
    print(json.dumps(out, ensure_ascii=False, indent=1))


def upload(img, url):
    req = urllib.request.Request(url, data=Path(img).read_bytes(), method='PUT', headers={'Content-Type': 'image/png'})
    with urllib.request.urlopen(req, timeout=300) as r:
        print(r.status)


def baixa(dest, url, ident=''):
    dest = Path(dest).resolve()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dados = urllib.request.urlopen(url, timeout=300).read()
    tmp = dest.with_suffix('.tmp')
    tmp.write_bytes(dados)
    tmp.rename(dest)
    with LOG.open('a') as f:
        f.write(json.dumps({'quando': time.strftime('%F %T'), 'dest': str(dest.relative_to(RAIZ)),
                            'ident': ident, 'modelo': 'magnific kling-25'}) + '\n')
    print(dest, len(dados))


if __name__ == '__main__':
    cmd, *a = sys.argv[1:]
    {'plano': plano, 'upload': upload, 'baixa': baixa}[cmd](*a)
