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


# ---------------------------------------------------------------------------------------------
# ARCO: trilha que muda a cada cena (pedido do Nei, 04/12: "nas cenas a música mudando").
# Camadas entram por intensidade; cada corte ganha um acento; tom sobe no clímax; riser + pancada
# na cartela e acorde final aberto. Tudo sintetizado: sem direitos de terceiros, sem API.
# ---------------------------------------------------------------------------------------------

def _lp(x, fc):
    """Passa-baixa de 1 polo aplicado 2x (corta o 'chiado' da serra)."""
    from scipy.signal import lfilter
    a = np.exp(-2 * np.pi * fc / SR)
    for _ in range(2):
        x = lfilter([1 - a], [1, -a], x)
    return x


def cordas(fs, dur, ataque=1.4):
    """Naipe de cordas: serras desafinadas (7 vozes por nota), filtradas, com vibrato lento."""
    t = np.arange(int(dur * SR)) / SR
    rng = np.random.default_rng(len(fs))
    s = np.zeros_like(t)
    for f in fs:
        for d in np.linspace(-0.006, 0.006, 7):
            ff = f * (1 + d) * (1 + 0.002 * np.sin(2 * np.pi * 5.2 * t + rng.random() * 6))
            fase = np.cumsum(ff) / SR
            s += 2 * (fase % 1) - 1
    s = _lp(s / (len(fs) * 7), 2400)
    env = np.minimum(1, t / ataque) * np.minimum(1, (dur - t) / 0.9)
    return s * env


def tambor(vel=1.0, grave=1.0):
    """Taiko/bumbo de cinema: varredura 110→42 Hz + estalo."""
    d = 1.6
    t = np.arange(int(d * SR)) / SR
    f = 42 + 68 * np.exp(-t * 18) * grave
    corpo = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2)
    estalo = np.random.default_rng(1).normal(0, 1, len(t)) * np.exp(-t * 60) * 0.25
    return vel * (corpo + _lp(estalo, 3000))


def riser(dur):
    """Ruído que sobe (respiração antes da pancada)."""
    t = np.arange(int(dur * SR)) / SR
    r = np.random.default_rng(2).normal(0, 1, len(t))
    r = _lp(r, 5000) * (t / dur) ** 2.2
    return 0.5 * r


def _sala(x, seg_ir=2.6):
    """Reverb de sala por convolução com cauda de ruído (deixa o som 'grande')."""
    from scipy.signal import fftconvolve
    n = int(seg_ir * SR)
    ir = np.random.default_rng(3).normal(0, 1, n) * np.exp(-np.arange(n) / SR * 2.6)
    ir = _lp(ir, 4500)
    ir /= np.sqrt(np.sum(ir ** 2))
    return fftconvolve(x, ir)[:len(x)]


def nivelar(x, cortes, final, total, base=-29.0):
    """Regra do Nei (04/12: "a música sobe muito de nível"): a cena muda pelo timbre (camadas),
    não pelo volume. Da 1ª cena à última o nível sobe no máximo 4 dB, a cartela mais 1 dB.
    O trecho do chat (antes da 1ª cena) fica como está."""
    from scipy.ndimage import uniform_filter1d
    t = np.arange(len(x)) / SR
    env = np.sqrt(np.maximum(uniform_filter1d(x ** 2, int(1.5 * SR)), 1e-8))
    alvo_db = np.interp(t, [cortes[0], cortes[-1] + 1, final, total], [base, base + 4, base + 5, base + 5])
    g_db = np.clip(alvo_db - 20 * np.log10(env), -16, 8)
    g_db *= np.clip((t - cortes[0]) / 1.2, 0, 1)  # entra suave depois do chat
    g_db = uniform_filter1d(g_db, int(0.4 * SR))
    return np.clip(x * 10 ** (g_db / 20), -0.98, 0.98)


def arco(dest, cortes, final, total, clima='esperanca', tom=0, bpm=66, semente=1):
    """cortes: inícios (s) de cada cena; final: início da cartela; total: duração (s).
    Intensidade por trecho: chat 0 → cenas 1..N crescendo → cartela = pancada e resolução."""
    rng = np.random.default_rng(semente)
    batida = 60 / bpm
    compasso = 4 * batida
    N = int((total + 4) * SR)
    seco, molhado = np.zeros(N), np.zeros(N)
    prog = CLIMAS[clima]
    marcos = [0.0] + list(cortes) + [final, total]
    nivel_de = lambda t: next((i for i in range(len(marcos) - 1) if marcos[i] <= t < marcos[i + 1]), len(marcos) - 2)
    n_cenas = len(cortes)
    clima_ = max(1, n_cenas - 1)  # cena do clímax (penúltima)

    def poe(buf, x, t0, g=1.0):
        a = int(max(0, t0) * SR)
        if a >= N:
            return
        buf[a:a + len(x)] += g * x[:N - a]

    t, i = 0.0, 0
    while t < final:
        nv = nivel_de(t)               # 0 = chat; 1..n = cena; n+1 = cartela
        sobe = 2 if nv >= clima_ else 0  # muda de tom no clímax: a música "abre"
        grau = GRAUS[prog[i % len(prog)]]
        k = tom + sobe
        dur_c = min(compasso, final - t) + 1.0
        # baixo de piano sempre; pad desde a cena 1; cordas da cena 2; tambor no clímax
        poe(molhado, piano(hz(k + grau[0] - 24), compasso + 1, 0.30 if nv else 0.18), t)
        if nv == 0:  # chat: batida de coração e notas soltas, quase nada
            for b in (0, 1):
                poe(seco, tambor(0.22, 0.4), t + b * 2 * batida)
                poe(seco, tambor(0.14, 0.4), t + b * 2 * batida + 0.28)
            poe(molhado, piano(hz(k + grau[2]), 3, 0.10), t + batida)
        else:
            notas = [grau[0], grau[1], grau[2], grau[1] + 12, grau[2], grau[1], grau[0] + 12, grau[2]]
            for j, n in enumerate(notas):
                if rng.random() < 0.15:
                    continue
                poe(molhado, piano(hz(k + n), 2.6, 0.12 + 0.05 * rng.random() + 0.02 * nv), t + j * batida / 2 + rng.normal(0, 0.01))
            poe(molhado, pad([hz(k + g - 12) for g in grau], dur_c) * (1 + 0.4 * nv), t)
        if nv >= 2:
            ganho = min(1.0, 0.35 + 0.22 * (nv - 2))
            poe(molhado, cordas([hz(k + g - 12) for g in grau] + [hz(k + grau[2])], dur_c, 0.8) * 0.5 * ganho, t)
        if nv >= clima_:
            poe(seco, tambor(0.9), t)
            poe(seco, tambor(0.55), t + 2 * batida)
            poe(molhado, cordas([hz(k + grau[2] + 12)], dur_c, 0.5) * 0.22, t)  # violino agudo
        t += compasso
        i += 1

    # acento em cada corte: o corte de cena "respira" junto com a música
    for c, tc in enumerate(cortes):
        if c > 0:
            poe(seco, tambor(0.35 + 0.1 * c, 0.8), tc - 0.05)
    # riser + pancada + acorde final aberto na cartela
    poe(seco, riser(1.6), final - 1.6)
    poe(seco, tambor(1.3, 1.2), final)
    poe(seco, tambor(0.9, 0.7), final + 0.02)
    g = GRAUS['I']
    k = tom + 2
    fim = total - final + 2.5
    poe(molhado, cordas([hz(k + x - 12) for x in g] + [hz(k + g[0])], fim, 0.3) * 0.6, final)
    poe(molhado, piano(hz(k + g[0] - 24), fim, 0.4), final)
    for j, n in enumerate((g[0], g[1], g[2], g[0] + 12)):
        poe(molhado, piano(hz(k + n + 12), fim, 0.18), final + 0.35 * j + 0.4)

    x = seco + _sala(molhado) * 0.9 + molhado * 0.5
    # curva de intensidade: chat baixo → cada cena um degrau acima → pico na pancada da cartela
    pts_t = [0.0] + [c + 0.3 for c in cortes] + [final - 0.05, final + 0.05, total + 4]
    pts_g = [0.5] + [0.38 + 0.62 * (j / max(1, n_cenas - 1)) for j in range(n_cenas)] + [1.0, 1.25, 0.9]
    x = x * np.interp(np.arange(N) / SR, pts_t, pts_g)
    x = x[:int(total * SR)]
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.85
    if n_cenas:
        x = nivelar(x, list(cortes), final, total)
    dest = Path(dest)
    tmp = dest.with_suffix('.seco.wav')
    est = np.stack([x, np.roll(x, int(0.011 * SR))], axis=1)
    wavfile.write(tmp, SR, (est * 32767).astype(np.int16))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(tmp), '-af',
                    f'afade=t=in:d=0.6,afade=t=out:st={max(0, total - 2.5):.2f}:d=2.5',
                    '-ar', '48000', str(dest)], check=True)
    tmp.unlink()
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
