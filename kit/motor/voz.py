"""Narração: ElevenLabs (voz pronta, mais emoção) ou voz clonada LOCAL (Chatterbox pelo inemavox),
sempre conferida por transcrição.

Cada fala é gerada, transcrita (Whisper local) e só é aceita se ≥ 85% igual ao texto; senão refaz (até 3x).
O balbucio que o Chatterbox às vezes solta no fim é cortado.
Configuração (variáveis de ambiente):
  INEMAVOX   pasta do inemavox (padrão ~/projetos/inemavox)
  VOZ_REF    wav de referência da SUA voz (10–20 s, limpo); padrão: voz-ref.wav na raiz do projeto
  VOZ_EXAG / VOZ_CFG  expressividade e aderência (padrão 0.6 / 0.6; 0.85/0.35 deixa o "s" chiado)
  VOZ_MOTOR  "elevenlabs" ou "chatterbox" (padrão chatterbox)
  ELEVEN_VOZ id da voz no ElevenLabs (padrão: Ana, feminina brasileira); ELEVEN_MODELO (padrão eleven_v3)
  ELEVEN_TAGS marcas de interpretação do eleven_v3 (padrão "[emotional] [softly]")
  ELEVENLABS_API_KEY  chave (variável ou ELEVEN_ENV=/caminho/.env; nunca imprima)
Na fala escreva "inteligência artificial", não "IA": a sigla sai mal pronunciada nas duas vozes.
Uso:  python3 voz.py saida.wav "texto da fala"
"""
import difflib, json, os, re, shutil, subprocess, sys, unicodedata, urllib.request
from pathlib import Path

INEMAVOX = Path(os.environ.get('INEMAVOX', Path.home() / 'projetos/inemavox'))
VOZ_REF = os.environ.get('VOZ_REF', str(Path(__file__).resolve().parent.parent.parent / 'voz-ref.wav'))  # padrão: voz-ref.wav na raiz
EXAG, CFG = os.environ.get('VOZ_EXAG', '0.6'), os.environ.get('VOZ_CFG', '0.6')
MOTOR = os.environ.get('VOZ_MOTOR', 'chatterbox')
ELEVEN_VOZ = os.environ.get('ELEVEN_VOZ', 'vibfi5nlk3hs8Mtvf9Oy')
ELEVEN_MODELO = os.environ.get('ELEVEN_MODELO', 'eleven_v3')
ELEVEN_TAGS = os.environ.get('ELEVEN_TAGS', '[emotional] [softly]')
WHISPER = 'http://127.0.0.1:' + os.environ.get('WHISPER_PORTA', '7871')


def dur(p):
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                          '-of', 'csv=p=0', str(p)]))


def norm(s):
    s = unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode()
    s = re.sub(r'\d+', lambda m: extenso(int(m.group())), s)  # o Whisper escreve "20"; o texto diz "vinte"
    return [EQUIV.get(w, w) for w in re.sub(r'[^a-z0-9 ]', ' ', s).split() if w != 'ponto']  # 'ponto club' sai '.club'


_UN = ('zero um dois tres quatro cinco seis sete oito nove dez onze doze treze quatorze quinze dezesseis '
       'dezessete dezoito dezenove').split()
_DZ = '_ _ vinte trinta quarenta cinquenta sessenta setenta oitenta noventa'.split()


def extenso(n):
    if n < 20:
        return _UN[n]
    if n < 100:
        return _DZ[n // 10] + ('' if n % 10 == 0 else ' e ' + _UN[n % 10])
    if n < 1000:
        c, r = divmod(n, 100)
        cent = 'cem' if n == 100 else ('cento duzentos trezentos quatrocentos quinhentos seiscentos setecentos '
                                        'oitocentos novecentos').split()[c - 1]
        return cent + ('' if r == 0 else ' e ' + extenso(r))
    if n < 1000000:
        m, r = divmod(n, 1000)
        mil = 'mil' if m == 1 else extenso(m) + ' mil'
        return mil + ('' if r == 0 else (' e ' if r < 100 or r % 100 == 0 else ' ') + extenso(r))
    return str(n)


# grafias que o Whisper troca sem a voz ter errado ("vó" sai "avó", "IA" sai "Ia")
EQUIV = {'avo': 'vo', 'pra': 'para'}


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


def _chave_eleven():
    if os.environ.get('ELEVENLABS_API_KEY'):
        return os.environ['ELEVENLABS_API_KEY']
    for c in (os.environ.get('ELEVEN_ENV', ''), Path.home() / 'projetos/openpcbotv2/.env'):
        if c and Path(c).exists():
            for linha in Path(c).read_text().splitlines():
                if linha.startswith('ELEVENLABS_API_KEY='):
                    return linha.split('=', 1)[1].strip().strip('"\'')
    sys.exit('ELEVENLABS_API_KEY não encontrada')


def _eleven(texto, wav):
    """Uma fala pelo ElevenLabs → wav 44,1 kHz."""
    tags = ELEVEN_TAGS + ' ' if ELEVEN_MODELO == 'eleven_v3' else ''
    st = {'stability': 0.5} if ELEVEN_MODELO == 'eleven_v3' else {'stability': 0.35, 'similarity_boost': 0.8, 'style': 0.35}
    body = json.dumps({'text': tags + texto, 'model_id': ELEVEN_MODELO, 'voice_settings': st, 'language_code': 'pt'}).encode()
    r = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{ELEVEN_VOZ}?output_format=mp3_44100_128',
                               data=body, headers={'xi-api-key': _chave_eleven(), 'Content-Type': 'application/json'})
    mp3 = wav.with_suffix('.mp3')
    mp3.write_bytes(urllib.request.urlopen(r, timeout=180).read())
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(mp3), str(wav)], check=True)


def falar(dest, texto, tentativas=3):
    dest = Path(dest)
    if dest.exists():
        return dest
    if MOTOR == 'elevenlabs':
        return _falar(dest, texto, tentativas)
    if not Path(VOZ_REF).exists():
        sys.exit(f'falta a voz de referência: grave 10–20 s da sua voz em {VOZ_REF} (ou aponte VOZ_REF), '
                 f'ou salve a sua gravação pronta em {dest}')
    return _falar(dest, texto, tentativas)


def _falar(dest, texto, tentativas):
    tmp = dest.parent / ('tmp_' + dest.stem)
    for t in range(1, tentativas + 1):
        shutil.rmtree(tmp, ignore_errors=True)
        tmp.mkdir(parents=True)
        g = tmp / 'generated.wav'
        if MOTOR == 'elevenlabs':
            try:
                _eleven(texto, g)
            except Exception as e:
                print(f'  voz: ElevenLabs falhou ({type(e).__name__}) na tentativa {t}', flush=True)
        else:
          with open(tmp / 'log.txt', 'w') as lg:
            subprocess.run(['timeout', '900', 'python3', 'tts_direct.py', '--text', texto, '--lang', 'pt',
                            '--engine', 'chatterbox', '--ref', VOZ_REF, '--outdir', str(tmp),
                            '--exaggeration', EXAG, '--cfg-weight', CFG, '--temperature', '0.7'],
                           cwd=INEMAVOX, stdout=lg, stderr=lg)
        if not g.exists():
            print(f'  voz: falhou a geração (tentativa {t}); veja {tmp}/log.txt', flush=True)
            continue
        ps = palavras(g, tmp.resolve())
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
