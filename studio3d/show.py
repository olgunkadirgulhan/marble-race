"""Flag quiz in 3D: a pirate captain asks, a parrot answers, every level in another city."""
import os, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import core, quiz
from PIL import Image, ImageDraw


def framed(im):
    """Flag on a grey mat with a dark outline, so white stripes stay visible on the white card"""
    b, m = 7, 26; c = Image.new('RGBA', (im.width + 2 * (b + m), im.height + 2 * (b + m)), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle((0, 0, c.width - 1, c.height - 1), 30, fill='#aeb6c8'); d.rectangle((m, m, c.width - m - 1, c.height - m - 1), fill='#1b1436')
    c.alpha_composite(im.convert('RGBA'), (b + m, b + m)); return c


def render(p, mp4, flag, NAME):
    if not core.on(p['n']): return None
    rnd = random.Random(p['seed']); qs = p['qs']; th = dict(bar='#1f6feb', hink='#ffffff', bg='#ffffff', ok='#12a150')
    def mk(q):
        im = framed(flag(q['c'], 900)); opts = [NAME[c] for c in q['opts']]
        return lambda s: core.card(f"LEVEL {q['lv']}/{len(qs)}", im, opts, NAME[q['c']], s, th, h=740)
    R = [dict(card=mk(q), a=NAME[q['c']], wrong=NAME[next(c for c in q['opts'] if c != q['c'])]) for q in qs]
    places = rnd.sample(['roma', 'venedik', 'liman', 'dag', 'gece', 'metro', 'gol'], 3)
    hook = rnd.choice(['Six flags. Only experts get them all.', 'Can you name all six flags?', 'Nobody gets level six right.'])
    ep = quiz.episode(Path(mp4).with_suffix(''), R, 27, 54, places, hook, 'Which country is this?', 'What level did you reach? Tell me below!', rnd)
    return core.make(ep, mp4)
