#!/usr/bin/env python3
"""route_options.py: from power-on to the option menu (port 4384), with pictures of each line, to see what it offers (a language?)."""
from steps import *

SCREEN = 0x800AE1CC
reach('film', lambda: u16(SCREEN) == 3, keys='START', limit=200)
reach('menu', lambda: u16(SCREEN) == 4, keys='START', limit=60); frames(90); shot('menu-settled')
press('UP', after=60); shot('menu-option')
press('START', after=200); say('screen', u16(SCREEN)); shot('option')
for k in range(1, 13):
    press('DOWN', after=30); shot(f'option-down-{k}')
report()
