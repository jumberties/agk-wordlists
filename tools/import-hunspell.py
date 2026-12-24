#!/usr/bin/env python3
"""Expands a Hunspell .dic and .aff into the plain forms of dictionaries/wordlist_xx.txt.

Usage, from the root of the repository: tools/import-hunspell.py xx path/to/xx.dic path/to/xx.aff
The rules of each language are in LANGUAGES. Only what is needed is understood: SET, FLAG, PFX and SFX with their
conditions and cross products, and the flags of words that are not valid on their own. Continuation classes are not
followed: they only give pronouns, which the keyboard builds by itself, and a diminutive of a diminutive. Forms with a
hyphen are left out too (see core/Enclitics.kt and the elisions of core/Language.kt).

A language with "select" keeps the short forms and the longer ones whose word family the shipped text or the project's
lists show: the rule comes from when every form took memory on the phone (829,000 Greek forms, 98 MB). Since the
dictionaries are compiled files read in place, what a form costs is its room in the file, and Greek keeps them all
(2026-12-08, docs/PREDICCIO.md §85: 0.6 points more words right for 5 MB). The same day the other fifteen were measured
(§88): all the forms where the file stays moderate, a wider selection where all of them cost 19 to 31 MB (Ukrainian,
Lithuanian, Slovak), and the old one where more forms gave nothing (Estonian, Armenian). On 2026-12-10 the phone's compiled
file of a language got a cap of 100 MiB (the project author's decision): Polish, Serbian and Latvian went back to a
selection and Lithuanian's got narrower (its HPLT layer had taken it to 102 MiB), each with room left for every vocabulary
pack switched on, and Bosnian takes from the Croatian and the Serbian lists the forms whose family
its own text shows (bs_hr, bs_sr; §95).
"""
import re
import sys
import unicodedata

KNOWN_WORDS = ("dictionaries/lexicon_{tag}.tsv", "dictionaries/extra_{tag}.tsv")


class Rule:
    def __init__(self, flag, strip, add, flags, condition, cross):
        self.flag, self.strip, self.add, self.flags, self.cross = flag, strip, add, flags, cross
        self.condition = condition


def split_flags(text, long_flags):
    """long_flags: True for two-letter flags (FLAG long), "num" for numbers between commas (FLAG num: the Serbian list)."""
    if long_flags == "num":
        return [flag for flag in text.split(",") if flag]
    return [text[i:i + 2] for i in range(0, len(text), 2)] if long_flags else list(text)


class Affixes:
    def __init__(self, path):
        text = open(path, "rb").read().removeprefix(b"\xef\xbb\xbf")  # hr_HR starts with a byte-order mark
        self.encoding = re.search(rb"^SET\s+(\S+)", text, re.M).group(1).decode()
        self.encoding = ENCODINGS.get(self.encoding.lower(), self.encoding)   # bg_BG: "SET microsoft-cp1251"
        decoded = text.decode(self.encoding)
        self.long_flags = "num" if re.search(r"^FLAG\s+num", decoded, re.M) else re.search(r"^FLAG\s+long", decoded, re.M) is not None
        # Flags of words that are no word on their own, or that must not be suggested.
        self.invalid = set(re.findall(r"^(?:NEEDAFFIX|FORBIDDENWORD|NOSUGGEST|ONLYINCOMPOUND|SUBSTANDARD)\s+(\S+)", decoded, re.M))
        # A suffix with this flag is a word only with a prefix that has it too (lv_LV: "jā" + the stem the suffix makes, the
        # debitive "jābrauc"; "vis" + the comparative, "vislabāks"): never one without the other.
        self.circumfix = set(re.findall(r"^CIRCUMFIX\s+(\S+)", decoded, re.M))
        # Flag aliases (AF, hr_HR): a word's "/360" stands for the flags of the 360th AF line.
        self.aliases = [m.group(1) for m in re.finditer(r"^AF\s+(\S+)\s*(?:#.*)?$", decoded, re.M)]
        if self.aliases and self.aliases[0].isdigit():
            self.aliases = self.aliases[1:]  # the first AF line is their number
        self.prefixes, self.suffixes = {}, {}
        crosses = {}
        for line in decoded.split("\n"):
            parts = line.split("#")[0].split()
            if len(parts) < 4 or parts[0] not in ("PFX", "SFX"):
                continue
            kind, flag = parts[0], parts[1]
            if parts[2] in ("Y", "N") and parts[3].isdigit():
                crosses[flag] = parts[2] == "Y"
                continue
            strip = "" if parts[2] == "0" else parts[2]
            add, _, flags = parts[3].partition("/")
            add = "" if add == "0" else add
            condition = parts[4] if len(parts) > 4 else "."
            pattern = re.compile(("^" + condition) if kind == "PFX" else (condition + "$")) if condition != "." else None
            table = self.prefixes if kind == "PFX" else self.suffixes
            table.setdefault(flag, []).append(Rule(flag, strip, add, split_flags(flags, self.long_flags), pattern, crosses.get(flag, False)))


def apply_suffix(word, rule):
    if rule.condition and not rule.condition.search(word):
        return None
    if rule.strip and not word.endswith(rule.strip):
        return None
    return word[: len(word) - len(rule.strip)] + rule.add


def apply_prefix(word, rule):
    if rule.condition and not rule.condition.search(word):
        return None
    if rule.strip and not word.startswith(rule.strip):
        return None
    return rule.add + word[len(rule.strip):]


def expand(word, flags, affixes, skip, keep=None):
    """The word and every form its flags give. [skip]: flags of forms the keyboard builds by itself; [keep]: which rules apply."""
    forms = {word}
    suffixed = []
    for flag in flags:
        if flag in skip:
            continue
        for rule in affixes.suffixes.get(flag, ()):
            if keep and not keep(word, rule) or affixes.invalid.intersection(rule.flags):
                continue
            form = apply_suffix(word, rule)
            if form and affixes.circumfix.intersection(rule.flags):
                # Only with its prefix: the one among the rule's own flags that is a circumfix too.
                for prefix_flag in rule.flags:
                    for prefix in affixes.prefixes.get(prefix_flag, ()):
                        if affixes.circumfix.intersection(prefix.flags):
                            whole = apply_prefix(form, prefix)
                            if whole:
                                forms.add(whole)
                continue
            if form:
                forms.add(form)
                suffixed.append((form, rule.cross))
    for flag in flags:
        if flag in skip:
            continue
        for rule in affixes.prefixes.get(flag, ()):
            form = apply_prefix(word, rule)
            if form:
                forms.add(form)
            # On the word itself a circumfix prefix is whole when the entry has its flag (hunspell-sk: "viac/F" is najviac,
            # "lepší/FP" najlepší); on a suffixed form it needs a suffix that is a circumfix too, which the loop above made.
            if rule.cross and not affixes.circumfix.intersection(rule.flags):
                for suffixed_form, cross in suffixed:
                    if cross:
                        form = apply_prefix(suffixed_form, rule)
                        if form:
                            forms.add(form)
    return forms


def all_forms(dic_path, aff_path, settings):
    """Every plain form, one at a time (some dictionaries give millions)."""
    affixes = Affixes(aff_path)
    # Productive prefixes give forms nobody writes (rejubilaserăți, niegołąbkowskimi); the usual ones are words of their own.
    if settings.get("no_prefixes"):
        affixes.prefixes = {}
    skip, respell, keep = settings.get("skip", ()), settings.get("respell", ()), settings.get("keep")
    drop = settings.get("drop")    # forms not to give, as a pattern (the Armenian "եւ" spelling of "և")
    with open(dic_path, encoding=affixes.encoding) as lines:
        next(lines)
        for line in lines:
            # The morphological fields some lists write after the word ("aligators/OoPp po:lietv1r", hunspell-sk and lv_LV after a
            # space, others after a tab) are no flags.
            line = MORPHOLOGY.sub("", line.strip().split("\t")[0])
            if not line or line.startswith("#"):
                continue
            word, _, text = line.partition("/")
            if not word:
                continue     # a line with flags and no word (HySpell has one)
            for ending, general, spelled in respell:
                if word.endswith(ending):
                    text = text.replace(general, spelled)
            if affixes.aliases and text.isdigit():
                text = affixes.aliases[int(text) - 1]
            flags = split_flags(text, affixes.long_flags)
            if affixes.invalid.intersection(flags):
                continue
            # Abbreviations and Roman numerals (AEA, XII): a keyboard does not need to suggest them.
            if len(word) > 1 and word.isupper():
                continue
            # The plural of a name is not worth a form: Fernández, not Fernándezs.
            for form in ({word} if word[0].isupper() else expand(word, flags, affixes, skip, keep)):
                form = unicodedata.normalize("NFC", form)
                if not (drop and drop.search(form)):
                    yield form


# "po:noun", "st:stem", "is:plural"…: a field of two letters, a colon and its value, at the end of a .dic line.
MORPHOLOGY = re.compile(r"(?:\s+[a-z]{2}:\S+)+\s*$")
# Names of encodings that Python calls otherwise.
ENCODINGS = {"microsoft-cp1251": "cp1251"}


def fold(word):
    decomposed = unicodedata.normalize("NFD", word.lower().replace("ς", "σ").replace("й", "\0"))
    return "".join(c for c in decomposed if not unicodedata.combining(c)).replace("\0", "й")


def known_beginnings(tag, layers=False):
    """The beginnings (four letters or more) of the words the text has shown. [layers]: also the words of the language's layers
    (dictionaries/layers/xx_*/lexicon.tsv: its Wikipedia), for a language whose own text is too small to show its word
    families: with Slovak's 20,000 words of text the selection left out seven in ten of the words a neutral text missed and
    the spelling dictionary had (docs/PREDICCIO.md, 2026-12-04). Only a filter: the forms kept are still the dictionary's."""
    import glob
    beginnings = set()
    names = [name.format(tag=tag) for name in KNOWN_WORDS] + (sorted(glob.glob(f"dictionaries/layers/{tag}_*/lexicon.tsv")) if layers else [])
    for name in names:
        with open(name, encoding="utf-8") as lines:
            for line in lines:
                if "\t" in line and not line.startswith("#"):
                    folded = fold(line.split("\t")[0])
                    beginnings.update(folded[:k] for k in range(4, len(folded) + 1))
    return beginnings


def is_word(form, apostrophe):
    """Only letters: no hyphens, nor the addresses and codes some lists have (3xl.net)."""
    return (form.replace("'", "") if apostrophe else form).isalpha()


def forms_of(tag, dic_path, aff_path):
    settings = LANGUAGES[tag]
    selection = settings.get("select")
    beginnings = known_beginnings(settings.get("beginnings", tag), settings.get("layers", False)) if selection else None
    apostrophe = settings.get("apostrophe", False)
    kept, total = set(), 0
    for form in all_forms(dic_path, aff_path, settings):
        form = form.translate(AS_TYPED)
        if not is_word(form, apostrophe) or (settings.get("one_accent") and unicodedata.normalize("NFD", form).count("\u0301") > 1):
            continue
        total += 1
        if selection:
            folded = fold(form)
            short, ending, minimum = selection
            # The beginning looked at is never shorter than [minimum] letters. Until 2026-12-08 a form too short for one was
            # left out, and with (8, 5, 5) that was every form of 9 letters («перекладу»), forms the old (5, 2, 5) had kept.
            if len(folded) > short and folded[:max(minimum, len(folded) - ending)] not in beginnings:
                continue
        kept.add(form)
    return kept, total


# What a keyboard types: the straight apostrophe, and i + j (OpenTaal writes every Dutch ij with the single letter).
AS_TYPED = str.maketrans({"ʼ": "'", "’": "'", "`": "'", "ĳ": "ij", "Ĳ": "IJ"})

def aragonese_rule(word, rule):
    """A spell checker can accept more than it should; a keyboard would suggest it (telefonoot, unidata)."""
    if rule.flag != "B":
        return True
    # The diminutives and augmentatives, which fit any noun.
    if "B" in rule.flags:
        return False
    # A feminine from any consonant: only the endings of adjectives and of people (chicot, zagal, francés, profesor).
    if rule.add == "a" and not rule.strip:
        return word.endswith(("or", "ol", "al", "ot", "et", "és", "ín"))
    return True


def latvian_rule(word, rule):
    """Not the vocative of the nouns in -s and -š, which is the bare stem (lv_LV labels the rule "is:vpv"): "aerosol", "afiks",
    "pārskaitījum" are what is left of aerosols, afikss and pārskaitījums when the last letter is not typed, and as words they
    would never be corrected. The ones people write (draug, kung) are words the text shows."""
    return not (rule.flag == "O" and not rule.add and rule.strip in ("s", "š"))


MPL = """# This file is available under the Mozilla Public License Version 1.1 (the "License"); you may not use this file except in
# compliance with the License. You may obtain a copy of the License at http://www.mozilla.org/MPL/
# Software distributed under the License is distributed on an "AS IS" basis, WITHOUT WARRANTY OF ANY KIND, either express
# or implied. See the License for the specific language governing rights and limitations under the License.
"""
SOURCE = "# Original files and licence: https://github.com/jumberties/agk-wordlists\n"
SELECTED = "# Changes by AGK (2026-11-05): the affix rules applied to give plain forms, and only part of them kept, as described in tools/import-hunspell.py.\n"

LGPL = ("# This list is free software under the GNU Lesser General Public License (version {}); WITHOUT ANY WARRANTY.\n"
        "# The original files, their licence and this script: https://github.com/jumberties/agk-wordlists\n")
SELECTED_22 = "# Changes by AGK (2026-11-22): the affix rules applied to give plain forms, and only part of them kept, as described in tools/import-hunspell.py.\n"
SELECTED_12 = "# Changes by AGK (2026-12-04): the affix rules applied to give plain forms, and only part of them kept, as described in tools/import-hunspell.py.\n"
ALL_FORMS = "# Changes by AGK (2026-12-08; only a selection of the forms until then): the affix rules applied to give plain forms, and what is not a word left out, as described in tools/import-hunspell.py.\n"
CAPPED = "# Changes by AGK (2026-12-10; all the forms from 2026-12-08, a shorter selection before): the affix rules applied to give plain forms, and only part of them kept, as described in tools/import-hunspell.py.\n"
WIDER = "# Changes by AGK (2026-12-08; a shorter selection until then): the affix rules applied to give plain forms, and only part of them kept, as described in tools/import-hunspell.py.\n"
LANGUAGES = {
    "el": {
        # No "select" since 2026-12-08: all the forms. In the others it is: forms of up to [0] letters, and the rest with a
        # known beginning: the form but for its last [1] letters, and never fewer than [2].
        # περίβλημά, only before a pronoun.
        "one_accent": True,
        "header": "# Greek word forms from el_GR 0.9 (Hunspell), by tools/import-hunspell.py: a Modification of its el_GR.dic.\n" + MPL +
            "# Original authors: Steve Stavropoulos, Evripidis Papakostas and the contributors in README_el_GR.txt.\n" + SOURCE +
            "# Changes by AGK (2026-12-08; a shorter selection from 2026-11-04): the forms with two accents, the abbreviations in\n"
            "# capitals and what is not a word left out, as described in tools/import-hunspell.py; converted to UTF-8.\n",
    },
    "an": {
        # C, D: pronouns after the verb. E, F, V: elided before or after a word.
        "skip": frozenset("CDEFV"),
        # Verbs in -car and -zar with the general flag A would give "buscé" and "comenzé": M and S are the rules with the spelling.
        "respell": (("car", "A", "M"), ("zar", "A", "S")),
        "keep": aragonese_rule,
        "header": "# Aragonese word forms expanded from an_ES 1.1.0 (Hunspell), by tools/import-hunspell.py: a Modification of its an_ES.dic and an_ES.aff.\n" + MPL +
            "# Copyright (C) 2011 Santiago Paricio. Copyright (C) 2011-2026 Juan Pablo Martínez. See README_an_ES.txt.\n" + SOURCE +
            "# Changes by AGK (2026-11-04): the affix rules applied to give plain forms, without forms with an apostrophe or\n"
            "# a hyphen, abbreviations, the plurals of proper names, diminutives and most feminines made from a consonant, and verbs in\n"
            "# -car and -zar with the rules M and S instead of A.\n",
    },
    "ro": {
        "no_prefixes": True,
        "header": "# Romanian word forms from RoSpell 3.3.10 (Hunspell), by tools/import-hunspell.py: a Modification of its ro_RO.dic and ro_RO.aff.\n" + MPL +
            "# Copyright (C) 2005-2013 Rospell Team, http://rospell.sourceforge.net. See README_EN.txt.\n" + SOURCE + ALL_FORMS,
    },
    "uk": {
        "select": (8, 5, 5),  # (5, 2, 5) until 2026-12-08
        "apostrophe": True,
        "header": "# Ukrainian word forms selected from the uk_UA dictionary of LibreOffice, based on dict_uk (Hunspell), by tools/import-hunspell.py: a Modification.\n" + MPL +
            "# Original package: Andriy Rysin, 2007-2017, https://github.com/brown-uk/dict_uk. See README_uk_UA.txt.\n" + SOURCE + WIDER,
    },
    "pl": {
        "select": (7, 4, 5),  # all the forms 2026-12-08 to 12-10 (235 MiB compiled on the phone), (8, 4, 5) to 12-22 (101 MiB with every vocabulary and the network, §121)
        "no_prefixes": True,
        "header": "# Polish word forms from the sjp.pl spelling dictionary, 2026-05-11 (Hunspell), by tools/import-hunspell.py.\n"
            "# Used under the Creative Commons Attribution 4.0 International licence, https://creativecommons.org/licenses/by/4.0/\n"
            "# Source: https://sjp.pl/sl/en/ See README_pl_PL.txt.\n" + CAPPED,
    },
    "nl": {
        "apostrophe": True,
        "header": "# Dutch word forms from the OpenTaal spelling dictionary (Hunspell), by tools/import-hunspell.py.\n"
            "# Used under the Creative Commons Attribution 3.0 Unported licence, https://creativecommons.org/licenses/by/3.0/\n"
            "# Creator: OpenTaal, https://opentaal.org. Source: https://github.com/OpenTaal/opentaal-hunspell See LICENSE.txt.\n" + ALL_FORMS,
    },
    "lt": {
        # The verb prefixes (ne-, be-, iš-, pri-…) on every form give 36 million: only the plain forms, the prefixed ones the text shows.
        "select": (8, 4, 5),  # (6, 1, 5) until 2026-12-08, (8, 5, 5) to 12-10 (101.9 MiB with the HPLT layer), (6, 5, 5) to 12-22: 101 MiB with the network (§95, §121)
        "no_prefixes": True,
        "header": "# Lithuanian word forms selected from ispell-lt (Hunspell lt_LT of LibreOffice), by tools/import-hunspell.py: a modified version.\n"
            "# Copyright (c) 2000-2020, Albertas Agejevas and contributors. All rights reserved. Used under its BSD-style licence:\n"
            "# redistributions must retain this notice, the conditions and the disclaimer, which are in COPYING next to the original files.\n"
            "# THIS SOFTWARE IS PROVIDED BY COPYRIGHT HOLDERS AND CONTRIBUTORS \"AS IS\" AND ANY EXPRESS OR IMPLIED WARRANTIES ARE DISCLAIMED.\n" +
            "# Changes by AGK (2026-11-15; a wider selection 2026-12-08 to 12-10, then a narrower one): the suffix rules applied to give plain forms, without the prefixes, and only part of them kept, as\n"
            "# described in tools/import-hunspell.py.\n",
    },
    # Serbian and Croatian (2026-11-22). The Serbian list is the Latin one of the package (sr-Latn), Ekavian and Ijekavian.
    "sr": {
        "select": (10, 5, 5),  # all the forms 2026-12-08 to 12-10 (134 MiB compiled on the phone; 84 with this, §95)
        "header": "# Serbian word forms from the Serbian spelling dictionary of LibreOffice by Milutin Smiljanić, sr-Latn.dic and\n"
            "# sr-Latn.aff (Hunspell), by tools/import-hunspell.py: a modified version. Offered under the GNU LGPL 3 or later, the MPL 2 or\n"
            "# later or the GNU GPL 3 or later; used under the first.\n" + LGPL.format("3 or later") + CAPPED,
    },
    "hr": {
        "header": "# Croatian word forms from hr_HR (Hunspell; Denis Lacković, 2003, and the maintainers of\n"
            "# https://github.com/krunose/hr-hunspell), by tools/import-hunspell.py: a modified version. Its README says LGPL/SISSL.\n"
            + LGPL.format("2.1") + ALL_FORMS,
    },
    # Indonesian and Afrikaans (2026-12-24). Not Icelandic: part of its list is CC BY-SA. Not Filipino: its list is GPL.
    "id": {
        "header": "# Indonesian word forms from id_ID (Hunspell; Kamus Indonesia, in the LibreOffice dictionaries), by tools/import-hunspell.py:\n"
            "# a modified version.\n" + LGPL.format("3") + "# Changes by AGK (2026-12-24): the affix rules applied to give plain forms, and what is not a word left out, as described in tools/import-hunspell.py.\n",
    },
    "af": {
        "header": "# Afrikaans word forms from af_ZA (Hunspell; Translate.org.za, in the LibreOffice dictionaries), by tools/import-hunspell.py:\n"
            "# a modified version.\n" + LGPL.format("2.1") + "# Changes by AGK (2026-12-24): the affix rules applied to give plain forms, and what is not a word left out, as described in tools/import-hunspell.py.\n",
    },
    # Slovak, Latvian, Estonian and Bulgarian (2026-12-04). The numbers of "select" are the neighbours' (Croatian, Lithuanian,
    # Russian; Estonian's endings are longer), still to be measured against each language's held-out text.
    "sk": {
        # ne- goes on verbs in one word (nemám, neviem), so the prefixes stay: the selection keeps the ones the text shows.
        "select": (8, 5, 5),  # (6, 1, 5) until 2026-12-08
        "layers": True,   # its text is small: the word families its Wikipedia layer shows count too (known_beginnings)
        "header": "# Slovak word forms selected from hunspell-sk 2.4.9 of 2026-09-25 (sk-spell, https://github.com/sk-spell/hunspell-sk, maintained\n"
            "# by Zdenko Podobný), by tools/import-hunspell.py: a Modification of its sk_SK.dic and sk_SK.aff. Offered under the GNU GPL 2,\n"
            "# the GNU LGPL 2.1 or the MPL 1.1; used under the last.\n" + MPL + SOURCE + WIDER,
    },
    "lv": {
        "select": (12, 5, 5),  # all the forms 2026-12-08 to 12-10 (124 MiB compiled on the phone; 91 with this, §95)
        "keep": latvian_rule,
        "layers": True,   # its text is small: the word families its Wikipedia layer shows count too (known_beginnings)
        "header": "# Latvian word forms from lv_LV 1.4.0 (Hunspell; Copyright (C) 2002-2020 Janis Eisaks, http://dict.dv.lv), by\n"
            "# tools/import-hunspell.py: a modified version.\n" + LGPL.format("2.1 or later") + CAPPED,
    },
    "et": {
        "select": (6, 2, 5),
        "layers": True,   # its text is small: the word families its Wikipedia layer shows count too (known_beginnings)
        "header": "# Estonian word forms selected from et_EE (the OpenOffice.org spelling dictionary adapted to MySpell by Jaak Pruulmann, under\n"
            "# the GNU LGPL, from the word list of the Institute of the Estonian Language, EKI), by tools/import-hunspell.py: a modified\n"
            "# version, without its compounds. The licence agreement of EKI's software, which allows any use and must stay unaltered\n"
            "# with every copy, is in README_et_EE.txt, next to the original files and in docs/licenses.\n"
            "# This list is free software under the GNU Lesser General Public License (its author names no version); WITHOUT ANY WARRANTY.\n"
            "# The original files, their licences and this script: https://github.com/jumberties/agk-wordlists\n" + SELECTED_12,
    },
    "bg": {
        "layers": True,   # its own text is mostly parliament: the word families its Wikipedia layer shows count too
        "header": "# Bulgarian word forms from OOo-spell-bg 4.3 of the bgOffice project (Hunspell; Copyright (C) 2001-2010 Radostin\n"
            "# Radnev, http://bgoffice.sourceforge.net), by tools/import-hunspell.py: a Modification of its bg_BG.dic and bg_BG.aff. Offered\n"
            "# under the GNU GPL 2 or later, the GNU LGPL 2.1 or later or the MPL 1.1; used under the last.\n" + MPL + SOURCE +
            "# Changes by AGK (2026-12-04): as below, and converted from Windows-1251 to UTF-8.\n" + ALL_FORMS,
    },
    # Belarusian (2026-12-05): its README offers CC BY-SA 4.0 or LGPLv3 and the .aff header says only CC BY-SA; its author confirmed
    # by mail that it may be used under the LGPLv3 (agk-corpus/noticies/permisos-2026-12-05).
    "be": {
        "apostrophe": True,   # сям'я, п'яць, аб'ява
        "layers": True,   # its own text is mostly news and Wikipedia sentences: the word families its Wikipedia layer shows count too
        "header": "# Belarusian word forms from be_BY (be-official.dic and be-official.aff, the Belarusian spellchecker dictionary for\n"
            "# the official orthography of 2008, based on the Belarusian Grammar Database, https://bnkorpus.info/grammar.html, by Aleś\n"
            "# Bułojčyk and Uładzimir Koščanka; the copy of LibreOffice of 2023-09), by tools/import-hunspell.py: a modified version.\n"
            "# Offered under CC BY-SA 4.0 or LGPLv3 (README_be_BY.txt); used under the LGPLv3, as its author confirmed on 2026-12-05.\n"
            + LGPL.format("3") + ALL_FORMS,
    },
    # Armenian and Georgian (2026-12-05).
    "hy": {
        "select": (6, 1, 5),
        "layers": True,   # its own text is mostly Wikipedia sentences and Tatoeba: the word families its Wikipedia layer shows count too
        # The reformed spelling writes the ligature և; HySpell also lists the two-letter "եւ" of the classical one (ագեւոր next to
        # ագևոր), and some forms with the apostrophe ՚ of the spoken language (կ՚ասեմ).
        "drop": re.compile(r"եւ|Եւ|՚"),
        "header": "# Armenian word forms selected from HySpell 3.0.1, reformed orthography (Dictionaries/Dictr/hy-r.dic and hy-r.aff;\n"
            "# https://github.com/hyspell/HySpell_3.0.1), by tools/import-hunspell.py: a modified version, without the forms written with\n"
            "# «եւ» for «և» or with the apostrophe ՚. Its licence, with the author's memo, which must go with every copy:\n" + '# AUTHOR\'S MEMO AND MIT LICENSE STATEMENT\n# ///////////////////////////////////////\n# Author: Haro Mherian, Ph.D. Mathematics, Computer Sciences, Linguistics, etc.\n# This software was originally created in 2008. Being the only linguistically complete Armenian spell-checker\n# tool (in both Classical and Reformed Orthographies), it was commercially available under "HySpell Armenian\n# Spell-Checker" name until June 2017. It was then made open source in order to promote software development\n# in the direction and advancement of the Armenian language.\n# For further information, as well as, further linguistic tools, please contact: www.hyspell.com\n# Copyright (c) 2017 hyspell.com\n# Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated\n# documentation files (the "Software"), to deal in the Software without restriction, including without limitation\n# the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software,\n# and to permit persons to whom the Software is furnished to do so, subject to the following conditions:\n# The above copyright notice, along with author\'s memo, and permission notice shall be included in all copies\n# or substantial portions of the Software.\n# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED\n# TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL\n# THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF\n# CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER\n# DEALINGS IN THE SOFTWARE.\n' + SELECTED_12.replace("2026-12-04", "2026-12-05"),
    },
    "ka": {
        "layers": True,
        "header": "# Georgian word forms from ka_GE.spell 0.1 (Gabriel Margiani, https://github.com/gamag/ka_GE.spell; the Firefox\n"
            "# dictionary ka-GE 0.1.0.0.2), made from word lists by Dato Bumbeishvili (https://github.com/bumbeishvili/GeoWordsDatabase, MIT\n"
            "# License) and Kevin Scannell (Crúbadán, http://crubadan.org/, CC BY 4.0), by tools/import-hunspell.py: a modified version.\n"
            "# Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation\n"
            "# files (the Software), to deal in the Software without restriction, including without limitation the rights to use, copy,\n"
            "# modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the\n"
            "# Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice\n"
            "# shall be included in all copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED «AS IS», WITHOUT\n"
            "# WARRANTY OF ANY KIND. Part of its words: Crúbadán language dataset by Kevin Scannell, CC BY 4.0,\n"
            "# https://creativecommons.org/licenses/by/4.0/\n" + ALL_FORMS,
    },
    "ru": {
        "header": "# Russian word forms from the dictionary of Alexander I. Lebedev (Hunspell), by tools/import-hunspell.py.\n"
            "# THIS IS A MODIFIED VERSION. Copyright (c) 1997-2008, Alexander I. Lebedev. All rights reserved.\n"
            "# Its conditions and disclaimer are in README_ru_RU.txt, next to the original files.\n" + ALL_FORMS,
    },
    # Slovenian (2026-12-12, docs/PREDICCIO.md §103): sl_SI of LibreOffice (Amebis, Tomaž Erjavec, Aleš Košir, Primož Peterlin;
    # affixes by Robert Ludvik), last changed there on 2012-10-16; its README offers the LGPL and the GPL, and AGK takes the LGPL.
    "sl": {
        "header": "# Slovenian word forms from sl_SI (Hunspell; Amebis, d.o.o., Tomaž Erjavec, Aleš Košir, Primož Peterlin; affix file by\n"
            "# Robert Ludvik; LibreOffice/dictionaries, 2012-10-16), by tools/import-hunspell.py: a modified version. Its README says GNU/LGPL and GNU/GPL.\n"
            + LGPL.format("2.1 or later") + "# Changes by AGK (2026-12-12): the affix rules applied to give plain forms, and what is not a word left out, as described in tools/import-hunspell.py.\n",
    },
}

# Bosnian has no list of its own (§38): it takes the Croatian and the Serbian forms (§68), all of them 2026-12-08 to 12-10, which
# made its compiled file 156 MiB. Since then, the ones whose family Bosnian's own text shows ("beginnings"), each list with its
# own rules: tools/import-hunspell.py bs_hr hr_HR.dic hr_HR.aff and bs_sr sr-Latn.dic sr-Latn.aff (88 MiB; §95).
BOSNIAN = "# Changes by AGK (2026-12-10): the affix rules applied to give plain forms, and only the ones kept whose word family the Bosnian text shows, as described in tools/import-hunspell.py.\n"
LANGUAGES["bs_hr"] = {**LANGUAGES["hr"], "select": (10, 5, 5), "beginnings": "bs",
                      "header": LANGUAGES["hr"]["header"].replace(ALL_FORMS, "") + BOSNIAN}
LANGUAGES["bs_sr"] = {**LANGUAGES["sr"], "select": (9, 5, 5), "beginnings": "bs",
                      "header": LANGUAGES["sr"]["header"].replace(CAPPED, "") + BOSNIAN}


def main(tag, dic_path, aff_path):
    kept, total = forms_of(tag, dic_path, aff_path)
    with open(f"dictionaries/wordlist_{tag}.txt", "w", encoding="utf-8") as out:
        out.write(LANGUAGES[tag]["header"] + "\n".join(sorted(kept)) + "\n")
    print(f"{tag}: {len(kept)} formes de {total}")


if __name__ == "__main__":
    main(*sys.argv[1:])
