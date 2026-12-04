"""Kling (pela SUA assinatura, CLI oficial `kling`) — anima uma imagem em clipe.

Pré-requisito: `npm i -g @klingai/cli-global` e `kling login` (uma vez).
Regras:
  - modelo kling-video-v3_0_turbo (melhor custo para animar 1 imagem), duração 3–15 s;
  - 720p SEMPRE (o padrão do servidor é 1080p, que gasta mais);
  - sem áudio nativo (em português a voz sai ruim — a narração entra depois);
  - a resposta bruta de cada pedido fica salva ANTES de esperar (job pago não cancela;
    id perdido = crédito perdido); a URL do resultado vale 24 h: baixar na hora.
Uso:
  python3 kling.py saida.mp4 primeiro.png "movimento em inglês" [--seg 5]
"""
import argparse, json, subprocess, sys, time, urllib.request
from pathlib import Path

MODELO = 'kling-video-v3_0_turbo'


def _kling(*args, timeout=900):
    r = subprocess.run(['kling', *args], capture_output=True, text=True, timeout=timeout)
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        return {'ok': False, 'raw': r.stdout[-500:], 'err': r.stderr[-500:]}


def creditos():
    d = _kling('account', timeout=60)
    return (d.get('body') or {}).get('availableRemainCredits')


def _urls(d):
    """Acha works[].url (sem marca d'água quando houver) em qualquer nível da resposta."""
    achados = []
    def walk(o):
        if isinstance(o, dict):
            if 'works' in o and isinstance(o['works'], list):
                for w in o['works']:
                    u = w.get('url_without_watermark') or w.get('url')
                    if u:
                        achados.append(u)
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
    walk(d)
    return achados


def _id(d):
    s = json.dumps(d)
    for chave in ('generationId', 'generation_id', 'taskId', 'task_id'):
        i = s.find(f'"{chave}"')
        if i >= 0:
            return s[i:].split(':', 1)[1].split('"')[1]
    return None


def clipe(dest, primeiro, prompt, segundos=5):
    dest = Path(dest)
    log = dest.with_suffix('.kling.json')
    gid = None
    if log.exists():  # retomada: já foi pedido e pago
        gid = _id(json.loads(log.read_text()))
    if not gid:
        seg = str(int(min(15, max(3, round(segundos)))))
        d = _kling('image_to_video', '--model', MODELO, '--image', str(primeiro),
                   '--duration', seg, '--resolution', '720p', prompt)
        log.write_text(json.dumps(d, ensure_ascii=False, indent=1))
        gid = _id(d)
        if not gid:
            print(f'  ❌ [kling] {dest.name}: sem generationId: {json.dumps(d)[:300]}', flush=True)
            return None
    t0 = time.time()
    while time.time() - t0 < 1800:
        d = _kling('query_tasks', gid, timeout=120)
        urls = _urls(d)
        if urls:
            dest.write_bytes(urllib.request.urlopen(urls[0], timeout=300).read())
            print(f'  [kling] {dest.name} pronto', flush=True)
            return dest
        if '"failed"' in json.dumps(d).lower() or '"fail"' in json.dumps(d).lower():
            print(f'  ❌ [kling] {dest.name} falhou: {json.dumps(d)[:300]}', flush=True)
            return None
        time.sleep(15)
    print(f'  ❌ [kling] {dest.name}: passou de 30 min (id {gid}); rode de novo para retomar', flush=True)
    return None


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('saida')
    ap.add_argument('primeiro')
    ap.add_argument('prompt')
    ap.add_argument('--seg', type=float, default=5)
    x = ap.parse_args()
    sys.exit(0 if clipe(x.saida, x.primeiro, x.prompt, x.seg) else 1)
