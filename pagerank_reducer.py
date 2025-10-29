#!/usr/bin/env python
# pagerank_reducer.py  -- Python2/3 compatible

import sys

DAMPING = 0.85
N = 12

current_page = None
incoming_rank = 0.0
links = []

def output_page(page, incoming_rank):
    new_rank = (DAMPING * incoming_rank) + ((1.0 - DAMPING) / float(N))
    sys.stdout.write("%s\tRANK:%0.6f\n" % (page, new_rank))

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split('\t', 1)
    if len(parts) != 2:
        continue
    page = parts[0]
    value = parts[1]

    if current_page is None:
        current_page = page

    if page != current_page:
        # flush previous
        output_page(current_page, incoming_rank)
        # reset
        current_page = page
        incoming_rank = 0.0
        links = []

    if value.startswith('RANK:'):
        # initial rank info — ignore for now (we compute new rank)
        pass
    elif value.startswith('LINK:'):
        # format LINK:source:contrib
        # split after 'LINK:'
        try:
            _, rest = value.split(':', 1)
            # rest = source:contrib
            src, contrib = rest.split(':', 1)
            incoming_rank += float(contrib)
        except Exception:
            # ignore malformed
            pass
    elif value.startswith('LINKS:'):
        # store outgoing links string (not strictly needed for rank)
        links_str = value[6:]
        if links_str:
            links = links_str.split('|')
        else:
            links = []

# final flush
if current_page:
    output_page(current_page, incoming_rank)
