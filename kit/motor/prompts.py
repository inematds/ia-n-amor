"""Transforma um spec (kit/comerciais/<id>.json) numa ficha de prompts prontos para copiar e colar
em qualquer ferramenta: Kling (app ou site), Agnes, ChatGPT/Gemini, CapCut. Não chama API nenhuma.

Uso:
  python3 prompts.py ../comerciais/c1-primeiro-amor.json          # imprime a ficha
  python3 prompts.py ../comerciais/*.json --pasta ../prompts/comerciais   # uma ficha .md por spec
"""
import argparse, json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from comercial import ESTILO, MESMO  # noqa: E402  (mesmo texto que o motor usa)


def ficha(s):
    p = s.get('personagens', {})
    L = [f"# {s['titulo']} — prompts prontos", '',
         f"Série: {s['serie']} · roteiro-fonte: `kit/comerciais/{s['id']}.json`", '',
         'Copie bloco por bloco. Imagem e movimento ficam em **inglês** (em português alguns geradores recusam).',
         'Narração e textos de tela ficam em português.', '',
         '## 1. Tela do chat (abre o comercial)', '']
    digitado = [x[1] for x in s['chat']['roteiro'] if x[0] == 'digita']
    if len(digitado) > 1:
        L.append(f'Digite `{digitado[0]}`, apague tudo e digite `{digitado[-1]}`.')
    else:
        L.append(f'Digite: `{digitado[0]}`')
    L += ['', f"Narração: “{s['chat']['fala']}”", '']
    if p:
        L += ['## 2. Personagens (gere primeiro, uma imagem por pessoa)', '',
              'Use cada imagem como referência nas cenas em que a pessoa aparece (no máximo 2 por cena).', '']
        for nome, desc in p.items():
            L += [f'**{nome}**', '```', f'{desc} Three-quarter view, medium close-up. {ESTILO}', '```', '']
    L += ['## 3. Cenas', '']
    for i, c in enumerate(s['cenas'], 1):
        refs = c.get('refs', [])
        motor = 'Kling (rosto e gesto)' if c['motor'] == 'kling' else 'Agnes (grátis)'
        L += [f"### Cena {i} · {motor}" + (f" · referência: {', '.join(refs)}" if refs else ''), '',
              'Imagem (primeiro quadro):', '```', f"{c['img']} {MESMO if refs else ''} {ESTILO}".replace('  ', ' '), '```',
              'Movimento (imagem → vídeo, 5 s, 720p, sem áudio):', '```', c['mov'], '```',
              f"Narração: “{c['fala']}”", '']
    f = s['final']
    L += ['## 4. Cartela final', '', f"Texto na tela: **{f['linha1']}** {f.get('linha2', '')}".rstrip(),
          '', f"Narração: “{f['fala']}”", '',
          '## 5. Montagem', '',
          'Na ordem: chat → cenas → cartela. Dissolve de 0,5 s entre as partes, legenda com a frase inteira,',
          'piano baixo por baixo da voz e volume final em −14 LUFS. No computador, `kit/motor/comercial.py` faz tudo;',
          'no celular, o CapCut faz o mesmo à mão.', '',
          '## Pedir para a IA escrever um parecido', '', '```',
          f"Escreva um comercial de 30 segundos no mesmo formato deste: começa com alguém digitando no chat de IA "
          f"“{digitado[-1]}”, depois 5 cenas curtas com uma frase de narração cada, e fecha com “{f['linha1']} "
          f"{f.get('linha2', '')}”. Troque a história por: [SUA HISTÓRIA]. Para cada cena, dê o prompt de imagem "
          f"em inglês, o prompt de movimento em inglês e a frase da narração em português.".replace('  ', ' '),
          '```', '']
    return '\n'.join(L)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('specs', nargs='+')
    ap.add_argument('--pasta')
    a = ap.parse_args()
    for sp in a.specs:
        s = json.loads(Path(sp).read_text())
        if a.pasta:
            Path(a.pasta).mkdir(parents=True, exist_ok=True)
            (Path(a.pasta) / f"{s['id']}.md").write_text(ficha(s))
            print(f"✔ {a.pasta}/{s['id']}.md")
        else:
            print(ficha(s))
