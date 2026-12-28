#!/usr/bin/env python3
"""texts.py <folder>: a picture of every option page, of a memory card message box and of the pause menu, to compare the texts with the HD
pack on and off (rule C54). Start it through run.sh, or on a set-up kit with the option on or off. Port 4384."""
import os, sys, time
from steps import *

SCREEN = 0x800AE1CC
OUT = os.path.abspath(sys.argv[1]); os.makedirs(OUT, exist_ok=True)
def look(name):
    r = call('screenshot_hires', path=f'{OUT}/{name}.png'); frames(3); say('PAGE', name, 'screen', u16(SCREEN), 'picture', r.get('ok'))
def state(op):
    r = call('savestate', slot=7, op=op)
    if not r.get('ok'): fail(f'state {op}: {r}')
    end = time.time() + 30
    while call('savestate_status').get('pending'):
        if time.time() > end: fail(f'state {op} never done')
        time.sleep(0.05)

reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=200); frames(90); press('UP', after=60); look('menu-option')
press('START', after=200); look('option'); state('save'); frames(10)
for i, name in enumerate(('game-option', 'button-configuration', 'records', 'display-adjust', 'memory-card')):
    state('load'); frames(30)
    for _ in range(i): press('DOWN', after=20)
    press('START', after=150); look(name)
    if name == 'memory-card':                                   # START asks, START again saves and answers in a box
        press('START', after=250); look('memory-card-message'); press('START', after=400); look('memory-card-saved')
state('load'); frames(30); press('UP', after=40); press('START', after=200)      # EXIT, the line above the first one
reach('menu-again', lambda: u16(SCREEN) == 4, keys='CROSS', limit=30); frames(90); press('DOWN', after=60)   # from OPTION to ARCADE
reach('select', lambda: u16(SCREEN) == 9, keys='CROSS START', limit=60); frames(100)
reach('fight', lambda: u16(SCREEN) == 8, keys='CROSS', limit=120); frames(900); look('fight')
press('START', after=100); look('pause')
for i in range(1, 4):
    press('DOWN', after=30); look(f'pause-{i}')
report(); say('TEXTS DONE')
