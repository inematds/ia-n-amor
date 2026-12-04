"""Trilha emocional gerada em código: piano suave + pad, sem direitos de terceiros, sem API, sem modelo.

Serve de fundo baixo para narração (fica a −20 dB sob a voz). Progressões clássicas de comercial:
  esperanca  I–V–vi–IV   (ex.: Dó–Sol–Lám–Fá)
  saudade    vi–IV–I–V   (começa no menor: mais melancólica)
  ternura    I–vi–IV–V
Uso:  python3 trilha.py saida.wav --seg 45 [--clima saudade] [--tom 0] [--bpm 66] [--semente 1]
"""
import argparse, subprocess
from pathlib import Path
import numpy as np
from scipy.io import wavfile

SR = 48000
GRAUS = {'I': (0, 4, 7), 'ii': (2, 5, 9), 'IV': (5, 9, 12), 'V': (7, 11, 14), 'vi': (9, 12, 16)}
CLIMAS = {'esperanca': ['I', 'V', 'vi', 'IV'], 'saudade': ['vi', 'IV', 'I', 'V'], 'ternura': ['I', 'vi', 'IV', 'V'],
          'aventura': ['vi', 'V', 'IV', 'V']}  # adrenalina: menor puxando para cima; usar bpm 86–92


def hz(semitom, base=261.63):  # Dó central
    return base * 2 ** (semitom / 12)


def piano(f, dur, vel=0.5):
    """Nota de 'piano' por síntese aditiva: harmônicos com decaimento e ataque curto."""
    t = np.arange(int(dur * SR)) / SR
    som = sum((0.6 ** k) * np.sin(2 * np.pi * f * (k + 1) * t * (1 + 0.0004 * k)) * np.exp(-t * (1.6 + 0.9 * k))
              for k in range(6))
    ataque = np.minimum(1, t / 0.008)
    return vel * som * ataque


def pad(fs, dur):
    """Acorde sustentado e macio (seno + leve desafinação), com entrada e saída lentas."""
    t = np.arange(int(dur * SR)) / SR
    s = sum(np.sin(2 * np.pi * f * t) + 0.5 * np.sin(2 * np.pi * f * 1.003 * t) for f in fs)
    env = np.minimum(1, t / 1.2) * np.minimum(1, (dur - t) / 1.2)
    return 0.05 * s * env


def compor(seg, clima='esperanca', tom=0, bpm=66, semente=1):
    rng = np.random.default_rng(semente)
    batida = 60 / bpm
    compasso = 4 * batida
    total = np.zeros(int((seg + 4) * SR))
    prog = CLIMAS[clima]
    n_comp = int(np.ceil(seg / compasso))
    for i in range(n_comp):
        grau = GRAUS[prog[i % len(prog)]]
        ini = i * compasso
        a = int(ini * SR)
        # pad do acorde (oitava de baixo)
        p = pad([hz(tom + g - 12) for g in grau], compasso + 1.2)
        total[a:a + len(p)] += p[:len(total) - a]
        # baixo na 1ª batida
        b = piano(hz(tom + grau[0] - 24), compasso + 1, 0.35)
        total[a:a + len(b)] += b[:len(total) - a]
        # arpejo de piano: 8 colcheias, com pausas e variação para soar tocado
        notas = [grau[0], grau[1], grau[2], grau[1] + 12, grau[2], grau[1], grau[0] + 12, grau[2]]
        for j, n in enumerate(notas):
            if i > 0 and rng.random() < 0.18:
                continue
            ti = ini + j * batida / 2 + rng.normal(0, 0.012)
            nota = piano(hz(tom + n), 2.6, 0.16 + 0.06 * rng.random())
            x = int(max(0, ti) * SR)
            total[x:x + len(nota)] += nota[:len(total) - x]
        # melodia simples a cada 2 compassos (nota longa do acorde, oitava de cima)
        if i % 2 == 1:
            m = piano(hz(tom + grau[2] + 12), 3.5, 0.22)
            x = int((ini + 2 * batida) * SR)
            total[x:x + len(m)] += m[:len(total) - x]
    total = total[:int(seg * SR)]
    return total / (np.max(np.abs(total)) + 1e-9) * 0.8


def gerar(dest, seg=45, clima='esperanca', tom=0, bpm=66, semente=1):
    dest = Path(dest)
    seco = dest.with_suffix('.seco.wav')
    x = compor(seg, clima, tom, bpm, semente)
    est = np.stack([x, np.roll(x, int(0.012 * SR))], axis=1)  # leve abertura estéreo
    wavfile.write(seco, SR, (est * 32767).astype(np.int16))
    # sala: ecos curtos encadeados (reverb barato) + corte de agudo + fade
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(seco), '-af',
                    'aecho=0.8:0.7:60|113|157|211:0.35|0.28|0.22|0.16,lowpass=f=6500,'
                    f'afade=t=in:d=1.5,afade=t=out:st={seg - 3}:d=3,loudnorm=I=-20', '-ar', '48000', str(dest)], check=True)
    seco.unlink()
    return dest


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('saida')
    ap.add_argument('--seg', type=float, default=45)
    ap.add_argument('--clima', default='esperanca', choices=list(CLIMAS))
    ap.add_argument('--tom', type=int, default=0)
    ap.add_argument('--bpm', type=int, default=66)
    ap.add_argument('--semente', type=int, default=1)
    a = ap.parse_args()
    gerar(a.saida, a.seg, a.clima, a.tom, a.bpm, a.semente)
