#!/usr/bin/env python3
"""Writes dictionaries/wordlist_xx.txt from a list with far more forms than a keyboard should keep, the most useful ones first.

Usage, from the root of the repository:
  tools/import-ranked.py sv LIMIT path/to/ordlista-sv.txt
  tools/import-ranked.py da LIMIT path/to/cor1.01b.tsv path/to/corext1.0.tsv
  tools/import-ranked.py nb LIMIT path/to/nob-fullforms-sources.tsv      (Norsk ordbank 2026; nn: 20260915_norsk_ordbank_nno.tsv)

LIMIT is the number of forms in the list that the keyboard does not have yet.

Swedish: the list already has every form. First the word families the shipped text shows, then the rest by length, and last
the forms in -s of another form (mostly genitives; core/WordShapes.kt builds the compounds).

Danish: the forms of COR (Det Centrale Ordregister) 1.01b that it marks as normed (the last column 1; the 0 ones are generated
comparisons nobody writes, "polygamere"), and those of COR.EXT 1.0 but their comparisons and adverbs; both CC0
(ordregister.dk). Words with a space, a hyphen, an apostrophe, a full stop or a digit are left out, and abbreviations in capitals
(ADA, AM). Ranked as the Swedish ones.

Norwegian (nb, nn): the full-form lists of Norsk ordbank (Språkbanken, the National Library of Norway, CC BY 4.0), only the forms
of the official dictionaries (source BOB for Bokmål, NOB for Nynorsk), not those only in Norsk Akademis ordbok (riksmål: efter,
sne) nor the suggestions; same filters and ranking as Danish.
"""
import collections
import heapq
import re
import sys

KNOWN_WORDS = ("dictionaries/lexicon_{tag}.tsv", "dictionaries/extra_{tag}.tsv")
SOURCE = "# Original files and licence: https://github.com/jumberties/agk-wordlists\n"
LGPL = "# This list is free software under the GNU Lesser General Public License, version 3; WITHOUT ANY WARRANTY.\n"
HEADERS = {
    "sv": "# Swedish word forms selected from ordlista-sv.txt of ordfinnare.se, the forms of SFOL 2.42 (Den Stora Fria Ordlistan), by tools/import-ranked.py: a modified version.\n"
          + LGPL + "# Copyright (C) 2003-2015 Goran Andersson.\n" + SOURCE
          + "# Changes by AGK (2026-11-05): only the forms described in the script kept.\n",
}


def known_counts(tag):
    counts = collections.Counter()
    for name in KNOWN_WORDS:
        with open(name.format(tag=tag), encoding="utf-8") as lines:
            for line in lines:
                if "\t" in line and not line.startswith("#"):
                    word, count = line.split("\t")[:2]
                    if count.strip().isdigit():
                        counts[word.lower()] = max(counts[word.lower()], int(count))
    return counts


def beginnings_of(words, shortest=4):
    found = set()
    for word in words:
        found.update(word[:k] for k in range(shortest, len(word) + 1))
    return found


def write_list(tag, forms):
    with open(f"dictionaries/wordlist_{tag}.txt", "w", encoding="utf-8") as out:
        out.write(HEADERS[tag] + "\n".join(sorted(forms)) + "\n")
    print(f"{tag}: {len(forms)} formes")


# Swedish.
def swedish_tier(word, words, beginnings):
    derived = word.endswith("s") and word[:-1] in words
    length = len(word)
    shown = word[: max(4, length - 4)] in beginnings
    if not derived and shown:
        return 0, length
    if not derived and length <= 9:
        return 1, length
    if derived and shown and length <= 10 and not word.endswith(("ornas", "arnas", "ernas", "ens", "ets")):
        return 2, length
    if not derived:
        return 3, length
    return 4, length


def swedish(limit, list_path):
    counts = known_counts("sv")
    beginnings = beginnings_of(counts, 4)
    with open(list_path, encoding="utf-8") as lines:
        words = {line.strip() for line in lines if line.strip()}
    new = [word for word in words if word not in counts]
    return set(heapq.nsmallest(limit, new, key=lambda word: swedish_tier(word, words, beginnings) + (word,)))


# Danish.
PLAIN = re.compile(r"^[^\W\d_]+$")
ABBREVIATION = re.compile(r"^[^\W\d_a-zæøåäöüé]{2,}s?$")
GENERATED = (".kompar", ".superl", ".adv")


def danish(limit, cor_path, ext_path):
    counts = known_counts("da")
    beginnings = beginnings_of(counts, 4)
    words = set()
    with open(cor_path, encoding="utf-8") as rows:
        for row in rows:
            cells = row.rstrip("\n").split("\t")
            if len(cells) >= 6 and cells[5] == "1" and PLAIN.match(cells[4]) and not ABBREVIATION.match(cells[4]):
                words.add(cells[4])
    with open(ext_path, encoding="utf-8") as rows:
        for row in rows:
            cells = row.rstrip("\n").split("\t")
            if len(cells) >= 8 and PLAIN.match(cells[7]) and not ABBREVIATION.match(cells[7]) and not any(mark in cells[6] for mark in GENERATED):
                words.add(cells[7])
    new = [word for word in words if word.lower() not in counts]
    print(f"da: {len(words)} formes a COR i COR.EXT, {len(new)} que el diccionari no té")
    return set(heapq.nsmallest(limit, new, key=lambda word: swedish_tier(word, words, beginnings) + (word,)))


# Norwegian.
OFFICIAL = {"nb": "BOB", "nn": "NOB"}


def norwegian(tag, limit, path):
    counts = known_counts(tag)
    beginnings = beginnings_of(counts, 4)
    words = set()
    with open(path, encoding="utf-8") as rows:
        for row in rows:
            cells = row.rstrip("\n").split("\t")
            if len(cells) >= 7 and OFFICIAL[tag] in cells[6].split(",") and PLAIN.match(cells[3]) and not ABBREVIATION.match(cells[3]):
                words.add(cells[3])
    new = [word for word in words if word.lower() not in counts]
    print(f"{tag}: {len(words)} formes a Norsk ordbank, {len(new)} que el diccionari no té")
    return set(heapq.nsmallest(limit, new, key=lambda word: swedish_tier(word, words, beginnings) + (word,)))


def main(tag, limit, *paths):
    limit = int(limit)
    if tag == "da":
        forms = danish(limit, *paths)
    elif tag in OFFICIAL:
        forms = norwegian(tag, limit, *paths)
    else:
        forms = swedish(limit, *paths)
    write_list(tag, forms)


if __name__ == "__main__":
    main(*sys.argv[1:])
