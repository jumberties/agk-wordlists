# A Good Keyboard: word lists

Word lists used by A Good Keyboard, an Android keyboard, that come from free spelling dictionaries. This repository makes them
available as their licences ask: the lists as the keyboard uses them, the original files, and how the first are made from the second.

The rest of the keyboard and its other dictionaries are not part of this repository.

| Language | List | Forms | Original | Authors | Licence chosen |
|---|---|--:|---|---|---|
| Greek | [`lists/wordlist_el.txt`](lists/wordlist_el.txt) | 278,497 | el_GR 0.9 (14/03/2015) | Steve Stavropoulos, Evripidis Papakostas and contributors | MPL 1.1 |
| Aragonese | [`lists/wordlist_an.txt`](lists/wordlist_an.txt) | 111,863 | an_ES 0.3.0 (13/10/2026) | Santiago Paricio, Juan Pablo Martínez | MPL 1.1 |
| Romanian | [`lists/wordlist_ro.txt`](lists/wordlist_ro.txt) | 212,170 | RoSpell 3.3.10 | Rospell Team | MPL 1.1 |
| Ukrainian | [`lists/wordlist_uk.txt`](lists/wordlist_uk.txt) | 322,129 | uk_UA of LibreOffice, based on dict_uk | Andriy Rysin | MPL 1.1 |
| Polish | [`lists/wordlist_pl.txt`](lists/wordlist_pl.txt) | 374,662 | sjp.pl, 2026-05-11 | sjp.pl | CC BY 4.0 |
| Dutch | [`lists/wordlist_nl.txt`](lists/wordlist_nl.txt) | 115,343 | OpenTaal, as in LibreOffice | OpenTaal | CC BY 3.0 |
| Russian | [`lists/wordlist_ru.txt`](lists/wordlist_ru.txt) | 273,829 | ru_RU of LibreOffice | Alexander I. Lebedev | Its own licence, like BSD; this is a modified version |
| Lithuanian | [`lists/wordlist_lt.txt`](lists/wordlist_lt.txt) | 217,695 | ispell-lt (lt_LT of LibreOffice) | Albertas Agejevas and contributors | Its own licence, BSD-style; this is a modified version |
| Basque | [`lists/wordlist_eu.txt`](lists/wordlist_eu.txt) | 245,000 | Xuxen 5.4.10, as in Debian hunspell-eu | Eleka Ingeniaritza Linguistikoa, Elhuyar Hizkuntza eta Teknologia | LGPL 3 or later |
| Swedish | [`lists/wordlist_sv.txt`](lists/wordlist_sv.txt) | 270,000 | SFOL 2.42, in the form list of [ordfinnare.se](https://ordfinnare.se/sa-funkar-ordlistan/) | Göran Andersson | LGPL 3 |
| Serbian | [`lists/wordlist_sr.txt`](lists/wordlist_sr.txt) | 258,836 | Serbian spelling dictionary of LibreOffice, sr-Latn (2019-04-19) | Milutin Smiljanić | LGPL 3 or later |
| Croatian | [`lists/wordlist_hr.txt`](lists/wordlist_hr.txt) | 191,014 | hr_HR of [krunose/hr-hunspell](https://github.com/krunose/hr-hunspell) (November 2026) | Denis Lacković and the maintainers | LGPL |
| Bosnian | [`lists/wordlist_bs.txt`](lists/wordlist_bs.txt) | 102,877 | bs_BA of LibreOffice | see its README | LGPL 2.1 or later |
| Norwegian Bokmål | [`lists/wordlist_nb.txt`](lists/wordlist_nb.txt) | 200,000 | Norsk ordbank bokmål, 2026-09-15 | Språkbanken, the National Library of Norway | CC BY 4.0 |
| Norwegian Nynorsk | [`lists/wordlist_nn.txt`](lists/wordlist_nn.txt) | 200,000 | Norsk ordbank nynorsk, 2026-09-15 | Språkbanken, the National Library of Norway | CC BY 4.0 |

Each original offers its licence or a choice of them, see its README or LICENSE in [`sources/`](sources/). The modified lists keep the licence shown above and
[`tools/import-ranked.py`](tools/import-ranked.py) is under the LGPL 3 ([`licenses/LGPL-3.0.txt`](licenses/LGPL-3.0.txt), with [`licenses/GPL-3.0.txt`](licenses/GPL-3.0.txt)), like the Basque and Swedish lists it makes.
come without warranty. [`tools/import-hunspell.py`](tools/import-hunspell.py) is under the MPL 1.1 ([`licenses/MPL-1.1.txt`](licenses/MPL-1.1.txt)).
CC BY: [4.0](https://creativecommons.org/licenses/by/4.0/), [3.0](https://creativecommons.org/licenses/by/3.0/); the Norwegian lists name Språkbanken, the
National Library of Norway, and keep only part of the forms of Norsk ordbank (those of Bokmålsordboka and Nynorskordboka). The Serbian, Croatian and
Bosnian lists are expanded from the Hunspell files in [`sources/`](sources/) by `tools/import-hunspell.py` and keep the LGPL. The Russian conditions and disclaimer are in
[`sources/ru_RU/README_ru_RU.txt`](sources/ru_RU/README_ru_RU.txt), the Lithuanian ones in [`sources/lt_LT/COPYING`](sources/lt_LT/COPYING).

## Aragonese, from the Aragonario

[`aragonario/`](aragonario/) holds the Aragonese map, forms, sentences and counts derived from the Aragonario of the Gobierno de Aragón, under **CC BY-SA 4.0**
(not one of the licences above). Their [README](aragonario/README.md) says what they are and what was changed.

## Basque, from EusCrawl

[`euscrawl/`](euscrawl/) holds Basque word counts derived from EusCrawl v2 (HiTZ and IXA, UPV/EHU): Creative Commons Attribution-ShareAlike
articles from Basque websites, under **CC BY-SA 4.0**. Their [README](euscrawl/README.md) lists the sources and says what was changed.

## Occitan, from Jornalet

[`jornalet/`](jornalet/) holds Occitan word counts derived from the news of Jornalet (ADÒC), under **CC BY-SA 4.0** (the news are
CC BY-SA 3.0). Their [README](jornalet/README.md) lists the articles and says what was changed.

## Occitan, from Wikipedia

[`viquipedia/`](viquipedia/) holds Occitan word counts derived from sentences of the Occitan Wikipedia (Leipzig Corpora Collection,
OcWikiAnnot), under **CC BY-SA 4.0**. Their [README](viquipedia/README.md) says what was changed.

## Catalan, from Softcatalà's dictionary

[`softcatala/`](softcatala/) holds Catalan verb forms taken from Softcatalà's dictionary (catalan-dict-tools), under the **GNU LGPL 2.1**
([`licenses/LGPL-2.1.txt`](licenses/LGPL-2.1.txt), with [`licenses/GPL-2.0.txt`](licenses/GPL-2.0.txt)). The original is in
[`sources/ca_softcatala/`](sources/ca_softcatala/); the [README](softcatala/README.md) says what was changed.

## What was changed

All the forms of a large dictionary would not fit in a phone's memory (all the Greek ones take about 98 MB), so most lists keep only part of them: short forms, and
longer ones whose word family the keyboard's own text shows. That step needs the keyboard's word counts, so the lists here are the reference. In every list: rules
applied to give plain forms; left out, forms with a hyphen, entries that are not words (3xl.net), abbreviations and the plurals of proper names; continuation classes
not followed. The settings of each language are in `LANGUAGES` in the script.

* **Greek:** the `.dic` already lists every form. Converted to UTF-8; forms with two accents left out.
* **Aragonese:** all forms kept, except diminutives and most feminines made from a consonant, which a spell checker can accept but a keyboard would suggest.
  Verbs in -car and -zar take the rules M and S instead of A (busqué, not buscé).
* **Romanian, Polish:** productive prefixes not applied (ne-, re-, nie-).
* **Ukrainian, Dutch:** the typographic apostrophe becomes the straight one. **Dutch:** the single letter ĳ becomes i + j.
* **Basque:** Hunspell chains suffixes, which gives about 2,900 million forms. Only the 500 endings the keyboard's text uses are generated, the rarer ones only for the stems that text shows; forms with a hyphen and proper names with an ending left out.
* **Swedish:** 270,000 of the 667,385 forms: first the word families the keyboard's text shows, then the rest by length, and last the forms in -s of another form, mostly genitives.

## Checksums of the originals

| File | SHA-256 |
|---|---|
| `sources/el_GR/el_GR.dic` | `e5b9b9c2cf05bbc59e03fe302b462dae85968f822f4fc219a8ed2879d6943720` |
| `sources/el_GR/el_GR.aff` | `868dfe13ad7d34251915a745e44d38542831463d56e60732ba3a5bc1dcca582a` |
| `sources/an_ES/an_ES.dic` | `7a551ae6fb720ab53f8bc052d4274ae4d60689f10be31e7d9425b761b78294e0` |
| `sources/an_ES/an_ES.aff` | `afce5cdfcb8fd72f64e8a42602c1594560f7cdc62db3d86f1b62cb5397db6438` |
| `sources/ro_RO/ro_RO.dic` | `c26a9356f598a0ae89e7be650f6bdd9ba70acce66b41d7ab14c0c68639b6ed33` |
| `sources/ro_RO/ro_RO.aff` | `0c83a02f0ac5202c068e60e1aef5ce99e13d7f6c92ae8e68ca8b9e06829edfd1` |
| `sources/uk_UA/uk_UA.dic` | `2e5a9e67be63bdb089b3459addb5d71113319d13768e277bcae20f3cc1ad5a93` |
| `sources/uk_UA/uk_UA.aff` | `2219dd15e9802adebc45722c60943b1472640260491af38dd3e43b07e75585e6` |
| `sources/pl_PL/pl_PL.dic` | `c0848440599eb88e5aca500418d5f389e562ec2c157b63dbe39d354658ffba49` |
| `sources/pl_PL/pl_PL.aff` | `82973651651aa930335c865b339b98db376ca3dbf3a661b70b9eeb71fdf41dca` |
| `sources/nl_NL/nl_NL.dic` | `bc28af45307700a9927ad5719184da44dfd7eed4f707b8c1477f6d8a21b586a6` |
| `sources/nl_NL/nl_NL.aff` | `f0233d4f721f4661cf5f4d05ed2739549322bf3b6b66764b55a38257e1e16e6f` |
| `sources/ru_RU/ru_RU.dic` | `f6047416a0204adbecf3a451b874ec8a97ee37e2cbc714466ef04d8dbcc0d6fc` |
| `sources/ru_RU/ru_RU.aff` | `38ce7d4af78e211e9bafe4bf7e3d6a2c420591136cb738ec6648f8fdf6524cd7` |
| `sources/eu_ES/eu_ES.dic` | `cbc809d1640e9ef66a238e45c3655f1b1ad0b595e394692d57444e9fe4c6a130` |
| `sources/eu_ES/eu_ES.aff` | `2e7f67678d95327b14615c2ef6f1019d727e2e531409a30e3edf526ccff111b6` |
| `sources/sv_SE/ordlista-sv.txt` | `a306590d572ea8146da59a1299df90b830c687f6760ccaab66a9bb9ae6bb475b` |

## Tatoeba sentences

The keyboard's dictionaries and neural networks also learn from sentences of [Tatoeba](https://tatoeba.org) (CC BY 2.0 FR).
[`attributions/tatoeba/`](attributions/tatoeba/) lists every sentence used, by language, with its number and author.
