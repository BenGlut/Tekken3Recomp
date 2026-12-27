#!/usr/bin/env python3
"""route_card.py: from power-on to the memory card page of the option menu (port 4384), one picture after each press.
To learn what the page asks before a save and load test is written."""
from steps import *

SCREEN = 0x800AE1CC
reach('film', lambda: u16(SCREEN) == 3, keys='START', limit=200)
reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=60); frames(90)
press('UP', after=60); press('START', after=200); say('screen', u16(SCREEN))
for k in range(4):
    press('DOWN', after=30)
shot('card-line')
press('START', after=200); say('screen', u16(SCREEN)); shot('card-page')
for k in range(1, 5):
    press('CROSS', after=200); say('screen', u16(SCREEN)); shot(f'card-after-{k}')
report()
