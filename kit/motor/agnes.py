"""Agnes AI — imagem (agnes-image-2.1-flash) e clipe (agnes-video-2.5-flash).

Chave: variável AGNES_API_KEY ou arquivo .env (AGNES_ENV=/caminho/.env, ou ./.env na raiz do kit).
Regras medidas (vêm de ~70 chamadas reais):
  - prompt em INGLÊS (em português o filtro da API recusa conteúdo legítimo com HTTP 400);
  - size em pixels ("1312x736"); o "ratio" é ignorado quando há referência;
  - no máximo 2 imagens de referência; com 3+ a imagem degrada;
  - ~1/3 das chamadas volta 503: repetir com espera crescente;
  - vídeo: mode "keyframe", seconds STRING "4".."12", size "720P"; limite de 6 pedidos/min (429).
Uso pela linha de comando:
  python3 agnes.py img  saida.png "prompt em inglês" [--ref a.png] [--ref b.png]
  python3 agnes.py clip saida.mp4 primeiro.png "movimento em inglês" [--ultimo b.png] [--seg 5]
"""
import argparse, base64, json, os, struct, subprocess, sys, time, urllib.error, urllib.request
from pathlib import Path

IMG_API = 'https://apihub.agnes-ai.com/v1/images/generations'
VID_API = 'https://apihub.agnes-ai.com/v1/videos'
VIDEO_MODEL = 'agnes-video-2.5-flash'
ESPERA_VIDEO = 2700  # 45 min de teto por clipe (a fila chega a ~25 min)


def _chave():
    if os.environ.get('AGNES_API_KEY'):
        return os.environ['AGNES_API_KEY']
    aqui = Path(__file__).resolve().parent
    for c in (os.environ.get('AGNES_ENV', ''), aqui.parent / '.env', aqui.parent.parent / '.env',
              Path.home() / 'projetos/agnes-nei/.env'):
        if c and Path(c).exists():
            for linha in Path(c).read_text().splitlines():
                if linha.startswith('AGNES_API_KEY='):
                    return linha.split('=', 1)[1].strip()
    sys.exit('AGNES_API_KEY não encontrada (variável de ambiente ou .env)')


def _req(url, body=None, timeout=400):
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None)
    r.add_header('Authorization', 'Bearer ' + _chave())
    if body is not None:
        r.add_header('Content-Type', 'application/json')
    return json.loads(urllib.request.urlopen(r, timeout=timeout).read())


def data_uri(png):
    tipo = 'jpeg' if str(png).lower().endswith(('.jpg', '.jpeg')) else 'png'
    return f'data:image/{tipo};base64,' + base64.b64encode(Path(png).read_bytes()).decode()


def imagem(dest, prompt, refs=None, size='1312x736', tentativas=6):
    """text2img (sem refs) ou img2img (1–2 refs locais). Devolve o caminho ou None."""
    refs = refs or []
    if len(refs) > 2:
        raise ValueError('no máximo 2 referências')
    body = {'model': 'agnes-image-2.1-flash', 'prompt': prompt, 'size': size,
            'extra_body': {'response_format': 'url'}}
    if refs:
        body['extra_body']['image'] = [data_uri(r) for r in refs]
    for t in range(1, tentativas + 1):
        try:
            u = _req(IMG_API, body)['data'][0]['url']
            b = urllib.request.urlopen(u, timeout=180).read()
            Path(dest).write_bytes(b)
            w, h = struct.unpack('>II', b[16:24]) if b[:4] == b'\x89PNG' else (0, 0)
            print(f'  [agnes img] {Path(dest).name} {w}x{h} · {len(refs)} ref', flush=True)
            return dest
        except urllib.error.HTTPError as e:
            print(f'    HTTP {e.code}: {e.read()[:120].decode(errors="ignore")}', flush=True)
            time.sleep(70 if e.code == 429 else 5 * t)
        except Exception as e:
            print(f'    falha {t}: {str(e)[:90]}', flush=True)
            time.sleep(5 * t)
    return None


COTA = Path(os.environ.get('AGNES_COTA', Path(__file__).resolve().parent.parent.parent / 'obra' / '.agnes-cota'))


class _vez:
    """Fila entre processos: com a cota do dia esgotada, um pedido de vídeo a cada 5 min (lock + carimbo)."""
    def __enter__(self):
        import fcntl
        self.f = open(str(COTA) + '.lock', 'a+')
        fcntl.flock(self.f, fcntl.LOCK_EX)
        if COTA.exists() and COTA.read_text().strip() == time.strftime('%Y-%m-%d'):
            ult = Path(str(COTA) + '.ultimo')
            falta = (float(ult.read_text()) + 305 - time.time()) if ult.exists() else 0
            if falta > 0:
                time.sleep(falta)
        return self

    def __exit__(self, *a):
        import fcntl
        Path(str(COTA) + '.ultimo').write_text(str(time.time()))
        fcntl.flock(self.f, fcntl.LOCK_UN)
        self.f.close()


def clipe(dest, primeiro, prompt, ultimo=None, segundos=5, aspecto='16:9', tentativas=8):
    """Anima uma imagem (e opcionalmente chega na segunda). Devolve o caminho ou None."""
    body = {'model': VIDEO_MODEL, 'prompt': prompt, 'mode': 'keyframe',
            'seconds': str(int(min(12, max(4, segundos)))), 'n': 1,
            'size': '720P', 'first_frame': data_uri(primeiro)}
    # desde 12/2026 o modo keyframe recusa aspect_ratio (HTTP 400): a proporção segue a imagem
    if ultimo:
        body['last_frame'] = data_uri(ultimo)
    vid = None
    t = q = 0
    while t < tentativas and q < 80:  # 80 x 5 min = ~6,5 h de fila com a cota esgotada
        t += 1
        try:
            with _vez():
                d = _req(VID_API, body, timeout=300)
            vid = d.get('id') or d.get('task_id') or d.get('video_id')
            break
        except urllib.error.HTTPError as e:
            msg = e.read()[:300].decode(errors="ignore")
            print(f'    HTTP {e.code}: {msg[:120]}', flush=True)
            if e.code == 429 and 'quota' in msg:  # cota do dia acabou: 1 pedido a cada 5 min, sem desistir
                COTA.write_text(time.strftime('%Y-%m-%d'))
                t, q = t - 1, q + 1
                continue
            time.sleep(70 if e.code == 429 else 30 * t)
        except Exception as e:
            print(f'    erro: {str(e)[:90]}', flush=True)
            time.sleep(10 * t)
    if not vid:
        print(f'  ❌ [agnes clip] {Path(dest).name}: job não aceito', flush=True)
        return None
    Path(str(dest) + '.job').write_text(vid)  # guarda o id para retomar
    return esperar(dest, vid)


def esperar(dest, vid):
    t0 = time.time()
    while time.time() - t0 < ESPERA_VIDEO:
        try:
            d = _req(VID_API + '/' + vid, timeout=120)
            st = d.get('status')
            if st == 'completed':
                u = (d.get('video_url') or d.get('url') or (d.get('metadata') or {}).get('url')
                     or (d.get('data') or [{}])[0].get('url'))
                Path(dest).write_bytes(urllib.request.urlopen(u, timeout=300).read())
                print(f'  [agnes clip] {Path(dest).name} pronto', flush=True)
                return dest
            if st == 'failed':
                print(f'  ❌ [agnes clip] {Path(dest).name} falhou: {json.dumps(d)[:150]}', flush=True)
                return None
        except Exception:
            pass
        time.sleep(15)
    print(f'  ❌ [agnes clip] {Path(dest).name}: passou do teto (job {vid}); rode de novo para retomar', flush=True)
    return None


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('modo', choices=['img', 'clip'])
    ap.add_argument('saida')
    ap.add_argument('a')
    ap.add_argument('b', nargs='?')
    ap.add_argument('--ref', action='append', default=[])
    ap.add_argument('--ultimo')
    ap.add_argument('--seg', type=int, default=5)
    x = ap.parse_args()
    if x.modo == 'img':
        ok = imagem(x.saida, x.a, x.ref)
    else:
        ok = clipe(x.saida, x.a, x.b, x.ultimo, x.seg)
    sys.exit(0 if ok else 1)
