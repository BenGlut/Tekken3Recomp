#!/usr/bin/env python3
"""music.py: in an arcade fight, 6 s of what each stage of the sound gives (logs/music/tap*.wav: 0 the sound chip's output, 1 the music
from the disc, 2 to the speakers, 3 the 24 voices), and the place on the disc. For music_check.py. Start it through run.sh with
PSX_X_DEBUG_PAUSE=1. Taken from the Gran Turismo 2 port."""
import json, os
from steps import *

SCREEN = 0x800AE1CC
D = f'{W}/logs/music'; os.makedirs(D, exist_ok=True); N = 6 * 44100
reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=200); frames(90); press('START', after=120)
reach('fight', lambda: u16(SCREEN) == 8, keys='CROSS', limit=200)
frames(900)
print(call('pause'))
st = call('spu_status'); cd = call('cdrom_state'); json.dump(dict(spu=st, cd=cd), open(f'{D}/state.json', 'w'))
def tap(t, start, n): return call('audio_wav', tap=t, path=f'{D}/tap{t}.wav', start=str(start), count=str(n))
for t in range(4): print(t, tap(t, tap(t, 0, 1)['tap_total'] - N, N))
print({k: st[k] for k in ('main_l', 'main_r', 'cd_l', 'cd_r')}, cd['last_sector'], 'file', cd['filter_file'], 'channel', cd['filter_channel'])
print('screen', u16(SCREEN))
