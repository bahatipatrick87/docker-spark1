#!/usr/bin/env python
# pagerank_mapper.py  -- Python2/3 compatible

import sys

DAMPING = 0.85
N = 12  # set to number of unique pages in webgraph.txt

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split()
    if len(parts) < 2:
        continue
    page = parts[0]
    links = parts[1:]
    out_degree = len(links)

    # Emit current rank initial (we'll use 1/N as starting rank)
    # Use string formatting compatible with python2
    sys.stdout.write("%s\tRANK:%0.6f\n" % (page, (1.0 / N)))

    # Distribute rank contribution (damping factor applied by reducer)
    if out_degree > 0:
        rank_contrib = (DAMPING / float(out_degree))
        for link in links:
            sys.stdout.write("%s\tLINK:%s:%0.6f\n" % (link, page, rank_contrib))
    else:
        # Dangling: distribute equally (simple approach)
        rank_contrib = DAMPING / float(N)
        for i in range(1, N + 1):
            target = "Page%d" % i
            sys.stdout.write("%s\tLINK:%s:%0.6f\n" % (target, page, rank_contrib))

    # Emit link structure
    sys.stdout.write("%s\tLINKS:%s\n" % (page, "|".join(links)))
