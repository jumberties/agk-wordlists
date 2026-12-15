#!/usr/bin/env python3
"""Generates dictionaries/wordlist_ast.txt from ast_ES.dic, a list of Asturian stems with simplified flags and no .aff.

Usage, from the root of the repository: tools/import-asturian.py path/to/ast_ES.dic

The flags say what kind of word each stem is; the forms come from the grammar rules written here:
  A, B  elisions and contractions: the keyboard builds those by itself.
  E, e  a noun: singular and plural.
  f     a noun with both genders (neñu, neña, neños, neñes).
  F     an adjective: those forms and the neuter (guapu, guapa, guapo, guapos, guapes).
  G     a verb that follows the regular endings.
  H     a verb with changes this list does not give (alendar: aliendo): only the tenses that keep the stem.
  D     says nothing more than G or H do.
A stem without flags is written as it is: that is where the list has the forms of the most irregular verbs.
G is not always right: tools/asturian-verb-exceptions.txt lists the verbs where it is not.

All the forms of all the verbs would not fit in a phone's memory, so a verb no text or list of the project shows only
gets its usual forms ([COMMON]); the verbs they do show get every tense.
"""
import sys
import unicodedata

KNOWN_WORDS = ("dictionaries/lexicon_ast.tsv", "dictionaries/extra_ast.tsv")
EXCEPTIONS = "tools/asturian-verb-exceptions.txt"

TENSES = {
    "ar": {
        "present": "o es a amos áis en",
        "preterite": "é asti ó emos astis aron",
        "imperfect": "aba abes ábamos abeis aben",
        "pluperfect": "ara ares áramos arais aren are",
        "future": "aré arás ará aremos aréis arán",
        "conditional": "aría aríes aríemos aríeis aríen",
        "subjunctive": "e es emos éis en",
        "imperative": "a ái",
        "non_finite": "ar ando áu ada ao aos aes",
    },
    "er": {
        "present": "o es e emos éis en",
        "preterite": "í isti ió imos istis ieron",
        "imperfect": "ía íes íemos íamos íeis íen",
        "pluperfect": "iera ieres iéramos ierais ieren iere",
        "future": "eré erás erá eremos eréis erán",
        "conditional": "ería eríes eríemos eríeis eríen",
        "subjunctive": "a as amos áis an",
        "imperative": "e éi",
        "non_finite": "er iendo íu ida ío íos",
    },
    "ir": {
        "present": "o es e imos ís en",
        "preterite": "í isti ió imos istis ieron",
        "imperfect": "ía íes íemos íamos íeis íen",
        "pluperfect": "iera ieres iéramos ierais ieren iere",
        "future": "iré irás irá iremos iréis irán",
        "conditional": "iría iríes iríemos iríeis iríen",
        "subjunctive": "a as amos áis an",
        "imperative": "e íi",
        "non_finite": "ir iendo íu ida ío íos",
    },
}
# What every verb gets; the verbs the project's text shows get every tense.
COMMON = ("present", "preterite", "non_finite", "subjunctive")
# What a verb with changes gets: these keep the stem. Most of the irregular ones are in IRREGULAR below.
SAME_STEM = ("imperfect", "future", "conditional", "non_finite")
# Verbs whose future or participle change too, and the verbs made from them: a rule would invent "teneré" or "facíu".
IRREGULAR_ENDINGS = ("tener", "venir", "poner", "salir", "valir", "facer", "dicir", "poder", "querer", "saber", "haber", "caber", "trayer", "traer",
                     "abrir", "cubrir", "escribir", "morrer", "romper", "golver", "volver", "oyer", "sonreír", "sonrir", "lleer", "anubrir")
# These are the end of too many regular verbs (ayudar, cantar, pidir, mover) to be matched by their ending.
IRREGULAR_WORDS = ("ver", "prever", "dar", "tar", "estar", "ser", "dir", "oír")
# Dialect letters no keyboard layout has.
NO_KEY = ("ḥ", "ḷ")
STRESSED = tuple("áéíóú")
PLAIN_STRESSED = str.maketrans("áéíóú", "aeiou")
VOWELS = tuple("aeiou")
# The endings of -uar verbs that take the stress on the u (acentúo, acentúes).
STEM_STRESSED = ("o", "es", "a", "en", "e")


def first_conjugation_form(stem, ending, tense):
    if stem.endswith("gu") and ending[0] in "eé":
        return stem[:-1] + "ü" + ending
    if stem.endswith("u") and not stem.endswith(("gu", "qu")) and tense in ("present", "subjunctive", "imperative") and ending in STEM_STRESSED:
        return stem[:-1] + "ú" + ending
    # c, g and z keep their sound before e (busqué, pagues, comience).
    if ending[0] in "eé":
        for last, spelled in (("c", "qu"), ("g", "gu"), ("z", "c")):
            if stem.endswith(last):
                return stem[: -len(last)] + spelled + ending
    return stem + ending


def other_conjugation_form(stem, ending, tense):
    """-er and -ir: conozo, conoz, sigo, lleísti, creyó, influyó, bulló."""
    if tense in ("present", "subjunctive") and ending[0] in "oaá":
        if stem.endswith("c"):
            return stem[:-1] + "z" + ending
        if stem.endswith("gu"):
            return stem[:-1] + ending
        if stem.endswith("qu"):
            return stem[:-2] + "c" + ending
    # conoz; but vence, after a consonant.
    if tense in ("present", "imperative") and ending == "e" and stem.endswith("c") and stem[-2:-1] in VOWELS:
        return stem[:-1] + "z"
    # The future and the conditional keep the whole infinitive.
    if tense in ("future", "conditional") or not ending.startswith("i"):
        return stem + ending
    glide = len(ending) > 1 and ending[1] in VOWELS + ("é", "ó")
    if stem.endswith(VOWELS) and not stem.endswith(("gu", "qu")):
        if glide:
            return stem + "y" + ending[1:]
        if ending == "ida":
            return stem + "ída"
        if not stem.endswith("u"):
            return stem + "í" + ending[1:]
    elif glide and stem.endswith(("ñ", "ll", "y", "x", "ch")):
        return stem + ending[1:]
    return stem + ending


def verb_forms(verb, tenses):
    kind, stem = verb[-2:], verb[:-2]
    table = TENSES.get(kind)
    if not table:
        return {verb}
    conjugate = first_conjugation_form if kind == "ar" else other_conjugation_form
    return {verb} | {conjugate(stem, ending, tense) for tense in tenses for ending in table[tense].split()}


def plural(word):
    for singular, many in (("áu", "aos"), ("éu", "eos"), ("íu", "íos"), ("ín", "inos"), ("icida", "icides"), ("ómada", "ómades"), ("ada", "aes"), ("ida", "íes"),
                           ("gua", "gües"), ("ca", "ques"), ("ga", "gues"), ("za", "ces"), ("u", "os"), ("a", "es"), ("á", "aes"), ("z", "ces")):
        if word.endswith(singular):
            return word[: -len(singular)] + many
    last = word[-1]
    if last in "eoi":
        return word + "s"
    if last in "íú":
        return word + "es"
    if last in "éó":
        return word + "s"
    # país, autobús and francés have a plural; crisis does not change.
    if last == "s" and not word.endswith(tuple(v + "s" for v in STRESSED)):
        return word
    if last in "srldjyxñn":
        if word[-2:-1] in STRESSED:
            return word[:-2] + word[-2].translate(PLAIN_STRESSED) + last + "es"
        return word + "es"
    return word + "s"


def feminine(word):
    for masculine, female in (("áu", "ada"), ("íu", "ida"), ("éu", "ea"), ("u", "a"), ("ón", "ona"), ("ín", "ina"), ("án", "ana"), ("és", "esa"), ("or", "ora"), ("ol", "ola")):
        if word.endswith(masculine):
            return word[: -len(masculine)] + female
    return None


def neuter(word):
    for masculine, form in (("áu", "ao"), ("íu", "ío"), ("éu", "eo"), ("u", "o")):
        if word.endswith(masculine):
            return word[: -len(masculine)] + form
    return None


def noun_forms(word, both_genders, adjective):
    forms = {word, plural(word)}
    if both_genders or adjective:
        female = feminine(word)
        if female:
            forms |= {female, plural(female)}
    if adjective and neuter(word):
        forms.add(neuter(word))
    return forms


def is_irregular(verb):
    return verb in IRREGULAR_WORDS or verb.endswith(IRREGULAR_ENDINGS)


def known_words():
    words = set()
    for name in KNOWN_WORDS:
        with open(name, encoding="utf-8") as lines:
            for line in lines:
                if "\t" in line and not line.startswith("#"):
                    words.add(line.split("\t")[0].lower())
    return words


def read_exceptions():
    """Verbs with the flag of the regular ones that are not: the stem changes in the present, or they are no verbs."""
    groups = {}
    with open(EXCEPTIONS, encoding="utf-8") as lines:
        for line in lines:
            if line.strip() and not line.startswith("#"):
                name, _, verbs = line.partition(":")
                groups[name] = set(verbs.split())
    return groups["changes"], groups["not_verbs"]


def forms_of_entry(word, flags, known, changes, not_verbs):
    forms = {word}
    if any(flag in flags for flag in "EefF"):
        forms |= noun_forms(word, "f" in flags, "F" in flags)
    if ("G" in flags or "H" in flags) and word.endswith(tuple(TENSES)) and word not in not_verbs and not is_irregular(word):
        if "H" in flags or word in changes:
            forms |= verb_forms(word, SAME_STEM)
        else:
            shown = (verb_forms(word, TENSES[word[-2:]]) & known) - {word}
            forms |= verb_forms(word, TENSES[word[-2:]] if shown else COMMON)
    return forms


def all_forms(dic_path):
    known = known_words()
    changes, not_verbs = read_exceptions()
    forms = set()
    with open(dic_path, encoding="utf-8") as lines:
        next(lines)
        for line in lines:
            word, _, flags = line.strip().partition("/")
            if not word or not word.replace("'", "").isalpha() or any(letter in word for letter in NO_KEY):
                continue
            # Abbreviations: a keyboard does not need to suggest them.
            if len(word) > 1 and word.isupper():
                continue
            forms |= {unicodedata.normalize("NFC", form) for form in forms_of_entry(word, flags, known, changes, not_verbs)}
    return forms


HEADER = """# Asturian word forms generated by tools/import-asturian.py from ast_ES.dic, a list of stems with simplified flags and without an affix
# file, nearly all of whose stems are those of the Softastur spelling dictionary. The forms come from this project's own grammar rules.
# ast_ES.dic states no licence; the Softastur dictionary it comes from is offered as MPL 1.1 (and, in its own README, as GPL 3 or later).
# This list is distributed under the Mozilla Public License 1.1, without warranty: https://github.com/jumberties/agk-wordlists
"""


def main(dic_path):
    forms = all_forms(dic_path)
    with open("dictionaries/wordlist_ast.txt", "w", encoding="utf-8") as out:
        out.write(HEADER + "\n".join(sorted(forms)) + "\n")
    print(f"ast: {len(forms)} formes")


if __name__ == "__main__":
    main(*sys.argv[1:])
