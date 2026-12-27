#!/usr/bin/env python3
"""route_measure.py: the measures of a new port, on the option menu and in a fight (port 4384; start it with PSX_X_DEBUG_PAUSE=1).
1. Button to picture, counted in VBlanks: the option menu is a still page; the game is paused, a direction is held, and it runs one
   VBlank at a time until the video memory shows another picture. The same count without a button must find no change.
2. In a fight: the raw answers about pictures, texture uploads, GTE use, pads and the host's delay go to logs/measure, to be read."""
import json, os
from steps import *

SCREEN = 0x800AE1CC
os.makedirs(f'{W}/logs/measure', exist_ok=True)
def keep(name, cmd=None, **kw):
    r = call(cmd or name, **kw); json.dump(r, open(f'{W}/logs/measure/{name}.json', 'w')); return r

def vram(name):
    p = f'{W}/logs/measure/{name}.png'
    if os.path.exists(p): os.remove(p)
    r = call('screenshot_file', path=p)
    for _ in range(300):
        if os.path.exists(p) and open(p, 'rb').read()[-8:-4] == b'IEND': return pixels(p)
        time.sleep(0.02)
    fail(f'no picture of the video memory: {r}')

def delay(key):
    """VBlanks until the picture changes, with `key` held ('' = nothing held); 0 = no change in 12."""
    r = call('pause')
    if not r.get('ok'): fail(f'no pause: {r}')
    base = vram('before')
    if key: put(1, key)
    n = 0
    for i in range(1, 13):
        r = call('step', frames=1, wait=True)
        if not r.get('ok'): fail(f'no step: {r}')
        if not same(base, vram('after'), 0.002): n = i; break
    put(1); call('continue'); frames(40)
    return n

reach('film', lambda: u16(SCREEN) == 3, keys='START', limit=200)
reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=60); frames(90)
press('UP', after=60); press('START', after=200); say('screen', u16(SCREEN)); shot('option-menu')
say('no button, VBlanks until a change (0 = none):', [delay('') for _ in range(2)])
say('button to picture, VBlanks:', [delay('DOWN' if k % 2 == 0 else 'UP') for k in range(8)])
for _ in range(5): press('DOWN', after=30)
press('CROSS', after=150); reach('menu-again', lambda: u16(SCREEN) == 4, keys='CROSS', limit=40)
press('DOWN', after=60)
reach('select', lambda: u16(SCREEN) == 9, keys='START', limit=60); frames(60)
reach('fight', lambda: u16(SCREEN) == 8, keys='CROSS', limit=200)
frames(400); shot('fight')
call('perf', reset=1); call('present_latency', reset=1)
b0, f0 = call('sio_burst_stats'), frame(); frames(600); b1, f1 = keep('sio_burst_stats'), frame()
say('SIO polling, calls a VBlank:', round((b1['calls'] - b0['calls']) / max(1, f1 - f0), 2))
keep('perf', window_ms=10000); keep('present_latency'); keep('latency', window=600)
last = frame(); keep('gpu_timeline', **{'from': last - 8, 'to': last}); keep('gte_frame_stats', frames=120); keep('gpu_state')
keep('hd_uploads'); keep('sio_state')
say('raw answers in logs/measure'); report()
