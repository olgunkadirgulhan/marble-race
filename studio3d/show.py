"""Flag quiz in 3D: a pirate captain asks, a parrot answers, every level in another city."""
import os, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import core, quiz


def render(p, mp4, flag, NAME):
    if not core.on(p['n']): return None
    rnd = random.Random(p['seed']); qs = p['qs']; th = dict(bar='#1f6feb', hink='#ffffff', bg='#ffffff', ok='#12a150')
    def mk(q):
        im = flag(q['c'], 900); opts = [NAME[c] for c in q['opts']]
        return lambda s: core.card(f"LEVEL {q['lv']}/{len(qs)}", im, opts, NAME[q['c']], s, th)
    R = [dict(card=mk(q), a=NAME[q['c']], wrong=NAME[next(c for c in q['opts'] if c != q['c'])]) for q in qs]
    places = rnd.sample(['roma', 'venedik', 'liman', 'dag', 'gece', 'metro', 'gol'], 3)
    hook = rnd.choice(['Six flags. Only experts get them all.', 'Can you name all six flags?', 'Nobody gets level six right.'])
    ep = quiz.episode(Path(mp4).with_suffix(''), R, 27, 54, places, hook, 'Which country is this?', 'What level did you reach? Tell me below!', rnd)
    return core.make(ep, mp4)
