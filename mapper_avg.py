#!/usr/bin/env python
from __future__ import print_function
import sys
import signal

# handle SIGPIPE so the script exits cleanly if downstream closes
try:
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
except:
    pass

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split()
    # expected: year temperature  (e.g., "2020 35")
    if len(parts) < 2:
        continue
    year = parts[0]
    temp_str = parts[1]
    try:
        temp = float(temp_str)
    except:
        continue
    # emit "year \t temp"
    # use print() so it's Python2/3 friendly
    print("{0}\t{1}".format(year, temp))
