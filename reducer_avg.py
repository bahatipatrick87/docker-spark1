#!/usr/bin/env python
from __future__ import print_function
import sys
import signal

try:
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
except:
    pass

current_year = None
sum_t = 0.0
count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split('\t', 1)
    if len(parts) != 2:
        continue
    year, temp_str = parts
    try:
        temp = float(temp_str)
    except:
        continue
    if current_year == year:
        sum_t += temp
        count += 1
    else:
        if current_year is not None:
            avg = sum_t / count if count != 0 else 0.0
            # print year and average with 2 decimal places
            print("{0}\t{1:.2f}".format(current_year, avg))
        current_year = year
        sum_t = temp
        count = 1

# final key
if current_year is not None:
    avg = sum_t / count if count != 0 else 0.0
    print("{0}\t{1:.2f}".format(current_year, avg))
