#!/usr/bin/env python3
import sys

DAMPING = 0.85
N = 12

for line in sys.stdin:
    parts = line.strip().split()
    if len(parts) < 2:
        continue

    page = parts[0]
    links = parts[1:]
    out_degree = len(links)

    # Emit current rank (initially uniform)
    print("{}\tRANK:{:.4f}".format(page, 1.0 / N))

    # Distribute rank to neighbors
    if out_degree > 0:
        rank_contribution = (DAMPING / out_degree)
        for link in links:
            print("{}\tLINK:{}:{:.4f}".format(link, page, rank_contribution))
    else:
        # Dangling node: distribute evenly (fallback)
        rank_contribution = DAMPING / N
        for i in range(1, N + 1):
            target = "Page{}".format(i)
            print("{}\tLINK:{}:{:.4f}".format(target, page, rank_contribution))

    # Emit link structure
    print("{}\tLINKS:{}".format(page, "|".join(links)))
