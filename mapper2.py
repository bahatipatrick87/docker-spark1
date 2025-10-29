#!/usr/bin/env python
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    parts = line.split(' ', 1)
    if len(parts) != 2:
        continue
    doc_id, content = parts
    words = content.split()
    for word in words:
        # output: word<TAB>docID (lowercase words for normalization)
        print "%s\t%s" % (word.lower(), doc_id)
