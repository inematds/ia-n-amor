"""Narração com voz clonada LOCAL (Chatterbox pelo inemavox) + conferência por transcrição.

Cada fala é gerada, transcrita (Whisper local) e só é aceita se ≥ 85% igual ao texto; senão refaz (até 3x).
O balbucio que o Chatterbox às vezes solta no fim é cortado.
Configuração (variáveis de ambiente):
  INEMAVOX   pasta do inemavox (padrão ~/projetos/inemavox)
  VOZ_REF    wav de referência da SUA voz (10–20 s, limpo); padrão: voz-ref.wav na raiz do projeto
  VOZ_EXAG / VOZ_CFG  expressividade e aderência (padrão 0.6 / 0.6; 0.85/0.35 deixa o "s" chiado)
Uso:  python3 voz.py saida.wav "texto da fala"
"""
import difflib, json, os, re, shutil, subprocess, sys, unicodedata, urllib.request
from pathlib import Path

INEMAVOX = Path(os.environ.get('INEMAVOX', Path.home() / 'projetos/inemavox'))
VOZ_REF = os.environ.get('VOZ_REF', str(Path(__file__).resolve().parent.parent.parent / 'voz-ref.wav'))  # padrão: voz-ref.wav na raiz
EXAG, CFG = os.environ.get('VOZ_EXAG', '0.6'), os.environ.get('VOZ_CFG', '0.6')
WHISPER = 'http://127.0.0.1:' + os.environ.get('WHISPER_PORTA', '7871')


def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', str(p)]))


def norm(s):
    s = unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode()
    s = re.sub(r'\d+', lambda m: extenso(int(m.group())), s)  # o Whisper escreve "20"; o texto diz "vinte"
    return [EQUIV.get(w, w) for w in re.sub(r'[^a-z0-9 ]', ' ', s).split()]


_UN = ('zero um dois tres quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezesseis '
       'dezessete dezoito dezenove').split()
_DZ = '_ _ vinte trinta quarenta cinquenta sessenta setenta oitenta noventa'.split()


def extenso(n):
    if n < 20:
        return _UN[n]
    if n < 100:
        return _DZ[n // 10] + ('' if n % 10 == 0 else ' e ' + _UN[n % 10])
    return str(n)


# grafias que o Whisper troca sem a voz ter errado ("vó" sai "avó", "IA" sai "Ia")
EQUIV = {'avo': 'vo'}


def palavras(wav, pasta):
    """Lista de palavras com tempo: whisper residente do inemavox, ou o transcritor de arquivo."""
    w16 = pasta / 'a16.wav'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(wav), '-ar', '16000', '-ac', '1', str(w16)], check=True)
    try:
        req = urllib.request.Request(WHISPER + '/transcrever', headers={'Content-Type': 'application/json'},
                                     data=json.dumps({'audio': str(w16.resolve()), 'lang': 'pt', 'words': True}).encode())
        segs = json.loads(urllib.request.urlopen(req, timeout=900).read())['segments']
    except Exception:
        subprocess.run(['python3', 'transcrever_v1.py', '--in', str(w16), '--outdir', str(pasta / 't'),
                        '--whisper-model', 'large-v3', '--src', 'pt', '--words'], cwd=INEMAVOX,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        segs = json.loads((pasta / 't/transcript.json').read_text())
        segs = segs.get('segments', segs) if isinstance(segs, dict) else segs
    return [w for s in segs for w in s.get('words', [])]


def falar(dest, texto, tentativas=3):
    dest = Path(dest)
    if dest.exists():
        return dest
    if not Path(VOZ_REF).exists():
        sys.exit(f'falta a voz de referência: grave 10–20 s da sua voz em {VOZ_REF} (ou aponte VOZ_REF), '
                 f'ou salve a sua gravação pronta em {dest}')
    tmp = dest.parent / ('tmp_' + dest.stem)
    for t in range(1, tentativas + 1):
        shutil.rmtree(tmp, ignore_errors=True)
        tmp.mkdir(parents=True)
        with open(tmp / 'log.txt', 'w') as lg:
            subprocess.run(['timeout', '900', 'python3', 'tts_direct.py', '--text', texto, '--lang', 'pt',
                            '--engine', 'chatterbox', '--ref', VOZ_REF, '--outdir', str(tmp),
                            '--exaggeration', EXAG, '--cfg-weight', CFG, '--temperature', '0.7'],
                           cwd=INEMAVOX, stdout=lg, stderr=lg)
        g = tmp / 'generated.wav'
        if not g.exists():
            print(f'  voz: falhou a geração (tentativa {t}); veja {tmp}/log.txt', flush=True)
            continue
        ps = palavras(g, tmp)
        ouvido = ' '.join(w['word'].strip() for w in ps)
        esperado = norm(texto)
        hits = [w for w in ps if norm(w['word'])[-1:] == esperado[-1:]]
        fim = (hits[-1]['end'] + 0.35) if hits else dur(g)
        fim = min(fim, dur(g))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(g), '-t', f'{fim:.2f}',
                        '-af', f'afade=t=out:st={max(0, fim - 0.08):.2f}:d=0.08', str(tmp / 'cortado.wav')], check=True)
        sem = difflib.SequenceMatcher(None, esperado, norm(ouvido)).ratio()
        print(f'  voz {dest.name} ({sem:.0%}): {ouvido}', flush=True)
        if sem >= 0.85:
            shutil.move(str(tmp / 'cortado.wav'), dest)
            shutil.rmtree(tmp, ignore_errors=True)
            return dest
    sys.exit(f'a fala não saiu fiel em {tentativas} tentativas: {texto!r}. Reescreva (números por extenso).')


if __name__ == '__main__':
    falar(sys.argv[1], sys.argv[2])
