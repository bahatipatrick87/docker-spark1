#!/usr/bin/env python3
import sys

current_word = None
doc_set = set()

def emit(word, docset):
    if not word:
        return
    # sort doc IDs for deterministic output
    docs = ",".join(sorted(docset))
    print(f"{word} -> {docs}")

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    if "\t" not in line:
        continue
    word, doc_id = line.split("\t", 1)
    word = word.strip()
    doc_id = doc_id.strip()

    if current_word == word:
        doc_set.add(doc_id)
    else:
        if current_word is not None:
            emit(current_word, doc_set)
        current_word = word
        doc_set = set([doc_id])

# last word
if current_word is not None:
    emit(current_word, doc_set)
