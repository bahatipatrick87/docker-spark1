#!/usr/bin/env python3
import sys
from collections import defaultdict

ranks = defaultdict(float)
for line in sys.stdin:
    parts = line.strip().split('\t')
    if len(parts) == 2 and parts[1].startswith('RANK:'):
        page = parts[0]
        try:
            ranks[page] = float(parts[1][5:])
        except:
            ranks[page] = 0.0

top_pages = sorted(ranks.items(), key=lambda x: x[1], reverse=True)[:10]

print("🏆 TOP 10 PAGES BY PAGERANK")
print("=" * 40)
i = 1
for page, rank in top_pages:
    print("{:2d}. {:15s} {:8.4f}".format(i, page, rank))
    i += 1
