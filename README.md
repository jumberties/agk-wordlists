# A Good Keyboard: word lists

Word lists used by A Good Keyboard, an Android keyboard, that come from free spelling dictionaries. This repository makes them
available as their licences ask: the lists as the keyboard uses them, the original files, and how the first are made from the second.

The rest of the keyboard and its other dictionaries are not part of this repository.

| Language | List | Forms | Original | Authors | Licence chosen |
|---|---|--:|---|---|---|
| Greek | [`lists/wordlist_el.txt`](lists/wordlist_el.txt) | 824,018 | el_GR 0.9 (14/03/2015) | Steve Stavropoulos, Evripidis Papakostas and contributors | MPL 1.1 |
| Aragonese | [`lists/wordlist_an.txt`](lists/wordlist_an.txt) | 489,653 | an_ES 1.1.0 (22/11/2026; until 2026-12-03, 0.3.0) | Santiago Paricio, Juan Pablo Martínez | MPL 1.1 |
| Romanian | [`lists/wordlist_ro.txt`](lists/wordlist_ro.txt) | 1,020,841 | RoSpell 3.3.10 | Rospell Team | MPL 1.1 |
| Ukrainian | [`lists/wordlist_uk.txt`](lists/wordlist_uk.txt) | 1,383,990 | uk_UA of LibreOffice, based on dict_uk | Andriy Rysin | MPL 1.1 |
| Swedish | [`lists/wordlist_sv.txt`](lists/wordlist_sv.txt) | 270,000 | SFOL 2.42, in the form list of [ordfinnare.se](https://ordfinnare.se/sa-funkar-ordlistan/) | Göran Andersson | LGPL 3 |
| Serbian | [`lists/wordlist_sr.txt`](lists/wordlist_sr.txt) | 1,430,983 | Serbian spelling dictionary of LibreOffice, sr-Latn (2019-04-19) | Milutin Smiljanić | LGPL 3 or later |
| Croatian | [`lists/wordlist_hr.txt`](lists/wordlist_hr.txt) | 1,017,744 | hr_HR of [krunose/hr-hunspell](https://github.com/krunose/hr-hunspell) (November 2026) | Denis Lacković and the maintainers | LGPL |
| Bosnian, Croatian forms | [`lists/wordlist_bs_hr.txt`](lists/wordlist_bs_hr.txt) | 667,227 | the same hr_HR | the same | LGPL |
| Bosnian, Serbian forms | [`lists/wordlist_bs_sr.txt`](lists/wordlist_bs_sr.txt) | 1,156,322 | the same sr-Latn | the same | LGPL 3 or later |
| Slovak | [`lists/wordlist_sk.txt`](lists/wordlist_sk.txt) | 1,153,294 | hunspell-sk 2.4.9 (25/09/2026) of [sk-spell](https://github.com/sk-spell/hunspell-sk) | sk-spell, maintained by Zdenko Podobný | MPL 1.1 |
| Latvian | [`lists/wordlist_lv.txt`](lists/wordlist_lv.txt) | 1,357,620 | lv_LV 1.4.0 (2020), [dict.dv.lv](http://dict.dv.lv) | Janis Eisaks | LGPL 2.1 or later |
| Bulgarian | [`lists/wordlist_bg.txt`](lists/wordlist_bg.txt) | 867,085 | OOo-spell-bg 4.3 (2010) of the [bgOffice](http://bgoffice.sourceforge.net) project | Radostin Radnev | MPL 1.1 |
| Estonian | [`lists/wordlist_et.txt`](lists/wordlist_et.txt) | 845,082 | et_EE of LibreOffice (2008), on the word list of the Institute of the Estonian Language (EKI) | Jaak Pruulmann; EKI | LGPL, with EKI's licence agreement |
| Belarusian | [`lists/wordlist_be.txt`](lists/wordlist_be.txt) | 1,258,830 | be_BY of LibreOffice (2023-09), official orthography of 2008, from the [Belarusian Grammar Database](https://github.com/Belarus/GrammarDB) | Aleś Bułojčyk, Uładzimir Koščanka | LGPL 3 (confirmed by its author, [`sources/be_BY/LICENCE-CHOSEN.md`](sources/be_BY/LICENCE-CHOSEN.md)) |
| Asturian | [`lists/wordlist_ast.txt`](lists/wordlist_ast.txt) | 296,382 | `ast_ES.dic`, a list of stems with simplified flags, nearly all of them those of the [Softastur](http://softastur.org) spelling dictionary | Softastur and contributors | MPL 1.1 (see below) |
| Slovenian | [`lists/wordlist_sl.txt`](lists/wordlist_sl.txt) | 879,566 | sl_SI of LibreOffice (2012-10-16), [LibreOffice/dictionaries](https://github.com/LibreOffice/dictionaries/tree/master/sl_SI) | Amebis, d.o.o., Tomaž Erjavec, Aleš Košir, Primož Peterlin; affix file by Robert Ludvik | LGPL (offered with the GPL) |
| Indonesian | [`lists/wordlist_id.txt`](lists/wordlist_id.txt) | 159,426 | id_ID (Kamus Indonesia) of [hunspell-id](https://github.com/shuLhan/hunspell-id), in [LibreOffice/dictionaries](https://github.com/LibreOffice/dictionaries/tree/master/id) (downloaded 2026-12-24) | hunspell-id authors: Benitius Brevoort, Andika Triwidada, Ammar Shadiq and others, see its README | LGPL 3 |
| Afrikaans | [`lists/wordlist_af.txt`](lists/wordlist_af.txt) | 148,143 | af_ZA of [LibreOffice/dictionaries](https://github.com/LibreOffice/dictionaries/tree/master/af_ZA) (downloaded 2026-12-24) | Translate.org.za: Bernard A. Nieuwoudt, Danie Viljoen, Dwayne Bailey, Renier de Vos | LGPL 2.1 |

Each original offers its licence or a choice of them, see its README or LICENSE in [`sources/`](sources/). The modified lists keep the licence shown above and
come without warranty. [`tools/import-ranked.py`](tools/import-ranked.py) is under the LGPL 3 ([`licenses/LGPL-3.0.txt`](licenses/LGPL-3.0.txt), with
[`licenses/GPL-3.0.txt`](licenses/GPL-3.0.txt)), like the Swedish list it makes; [`tools/import-hunspell.py`](tools/import-hunspell.py) is under the
MPL 1.1 ([`licenses/MPL-1.1.txt`](licenses/MPL-1.1.txt)). The Serbian, Croatian, Bosnian, Latvian, Estonian, Belarusian, Slovenian, Indonesian and Afrikaans lists are expanded from the Hunspell files in [`sources/`](sources/)
by `tools/import-hunspell.py` and keep the LGPL. The Estonian list also keeps the licence agreement of EKI's software, which allows any use
(also selling) provided the agreement stays unaltered with every copy: it is in [`sources/et_EE/README_et_EE.txt`](sources/et_EE/README_et_EE.txt).

## The licence of the Asturian list

`ast_ES.dic` ([`sources/ast_ES/`](sources/ast_ES/)) states no licence. The Softastur dictionary it comes from is declared as MPL 1.1 where it is
distributed for Mozilla and LibreOffice, while the README inside its package says GPL 3 or later. This project takes the MPL 1.1
([`licenses/MPL-1.1.txt`](licenses/MPL-1.1.txt)) and publishes the list, the original and the rules under it. If Softastur says otherwise, write to
agk@ukognos.com and it will be changed or withdrawn.

## Aragonese, from the Aragonario

[`aragonario/`](aragonario/) holds the Aragonese map, forms, sentences, counts and variety lists derived from the Aragonario of the Gobierno de Aragón, under **CC BY-SA 4.0**
(not one of the licences above). Their [README](aragonario/README.md) says what they are and what was changed.

## What was changed

Some lists keep only part of the forms of a large dictionary: short forms, and longer ones whose word family the keyboard's own
text shows. The rule comes from when every form took memory on the phone (all the Greek ones, about 98 MB). That step needs the keyboard's word counts, so the lists here are the reference.
Since 2026-12-08 the Greek, Romanian, Croatian, Serbian, Bulgarian, Belarusian and Latvian lists have every form the rules give (before: 212,170 Romanian forms,
191,014 Croatian, 258,836 Serbian, 220,853 Bulgarian, 309,583 Belarusian and 284,784 Latvian), and the Ukrainian and Slovak ones a wider part (forms of up to 8 letters,
and longer ones whose beginning, without the last 5 letters but never shorter than 5, is that of a known word; before, 322,129 and 353,121 forms). Estonian, Swedish and Aragonese are as they were.
Since 2026-12-10 the file the phone compiles for a language may not pass 100 MiB, and the Serbian and Latvian lists are a part again: Serbian, forms of up to
10 letters and longer ones of a known word family (the beginning without the last 5 letters); Latvian, up to 12 and the same. Bosnian, which has no list
of its own, takes from the Croatian and the Serbian dictionaries the forms whose family the Bosnian text shows (up to 10 and 9 letters, and the longer
ones of a known family): `bs_hr` and `bs_sr` in `LANGUAGES`. In every list: rules
applied to give plain forms; left out, forms with a hyphen, entries that are not words (3xl.net), abbreviations and the plurals of proper names; continuation classes
not followed. The settings of each language are in `LANGUAGES` in the script.

* **Asturian:** `ast_ES.dic` has no affix file; the forms come from grammar rules written in [`tools/import-asturian.py`](tools/import-asturian.py)
  (with [`tools/asturian-verb-exceptions.txt`](tools/asturian-verb-exceptions.txt)). Verbs that the keyboard's own text does not show only get their usual tenses;
  the script also reads that text's word counts, so the list here is the reference.
* **Greek:** the `.dic` already lists every form. Converted to UTF-8; forms with two accents left out. Since 2026-12-08 all the other
  forms are kept (before, 278,497 of them: those of up to 8 letters and the longer ones of known word families).
* **Aragonese:** all forms kept, except diminutives and most feminines made from a consonant, which a spell checker can accept but a keyboard would suggest.
  Verbs in -car and -zar take the rules M and S instead of A (busqué, not buscé).
* **Romanian:** productive prefixes not applied (ne-, re-).
* **Ukrainian:** the typographic apostrophe becomes the straight one.
* **Belarusian (2026-12-06):** from be_BY of LibreOffice; forms with the apostrophe kept (сям'я, аб'ява).
* **Bulgarian (2026-12-05):** from the original OOo-spell-bg 4.3 package, whose `Copyright` file offers GPL 2+, LGPL 2.1+ or MPL 1.1 (LibreOffice's
  copy carries only the GPL text); converted from Windows-1251 to UTF-8.
* **Slovak, Latvian and Estonian (2026-12-04):** the word families (Slovak and Estonian; Latvian until 2026-12-08) come from the keyboard's text and also from its Wikipedia counts (`"layers": True`),
  as their own text is small. Morphological fields after an entry are not read as flags; a suffix and a prefix marked `CIRCUMFIX` go only together
  (Latvian «jā-» + the debitive, Slovak «naj-» + the superlative). Slovak: words marked `NOSUGGEST` (vulgar) left out. Latvian: the vocative of the
  nouns in -s and -š, which is the bare stem, left out. Estonian: compounds are not expanded (the keyboard reads them as two known words).
* **Swedish:** 270,000 of the 667,385 forms: first the word families the keyboard's text shows, then the rest by length, and last the forms in -s of another form, mostly genitives.

## Checksums of the originals

| File | SHA-256 |
|---|---|
| `sources/ast_ES/ast_ES.dic` | `1cabe54b6222782be78a8f64fc5e35c02f43315b921d949b65fe59d5ab1e1f80` |
| `sources/sl_SI/sl_SI.dic` | `e157aabf1a20d21f639d04cf79f019ff1a3eb623c6780a726ffa4293787fa0ab` |
| `sources/sl_SI/sl_SI.aff` | `3cb3e84824959928c8004e07b37b9d2bcb84176095f514e134f006dbb14a0beb` |
| `sources/id_ID/id_ID.dic` | `775ff17a52801f3d2ee80120952fb44cc9bac6c3cf61740de775e439851a5803` |
| `sources/id_ID/id_ID.aff` | `c625d5b237a489c452cf1f9c666600103e8093667dff89e7030a24217995dc79` |
| `sources/af_ZA/af_ZA.dic` | `8d806f90146059ea18b49c2352d188bd27dcc571a06815794facaa176aa5a5de` |
| `sources/af_ZA/af_ZA.aff` | `fdfcdd04d700fc4ac94be63930167fa942ee5ffb471b52a6f4e0c68362dd63d2` |
| `sources/el_GR/el_GR.dic` | `e5b9b9c2cf05bbc59e03fe302b462dae85968f822f4fc219a8ed2879d6943720` |
| `sources/el_GR/el_GR.aff` | `868dfe13ad7d34251915a745e44d38542831463d56e60732ba3a5bc1dcca582a` |
| `sources/an_ES/an_ES.dic` | `2eddd5cc7acd45a8e651864b29cc5a6442114eddf900d43292fbe7bbb9dd93c6` |
| `sources/an_ES/an_ES.aff` | `d0f95c548ebf994824a61fb03ebe4fd9f0099454b34a3c28e74a975934cd3dfd` |
| `sources/ro_RO/ro_RO.dic` | `c26a9356f598a0ae89e7be650f6bdd9ba70acce66b41d7ab14c0c68639b6ed33` |
| `sources/ro_RO/ro_RO.aff` | `0c83a02f0ac5202c068e60e1aef5ce99e13d7f6c92ae8e68ca8b9e06829edfd1` |
| `sources/uk_UA/uk_UA.dic` | `2e5a9e67be63bdb089b3459addb5d71113319d13768e277bcae20f3cc1ad5a93` |
| `sources/uk_UA/uk_UA.aff` | `2219dd15e9802adebc45722c60943b1472640260491af38dd3e43b07e75585e6` |
| `sources/sk_SK/sk_SK.dic` | `224d14bfd4088e36ab5a4b40808a5786eaaa6be22b3c5f0fbf4b7b279fea2152` |
| `sources/sk_SK/sk_SK.aff` | `7170b067475451eeb7d3667efb7329dc0384235fe8484aafeb251c3cb08a5931` |
| `sources/lv_LV/lv_LV.dic` | `bf7d054e28bc5e44df19410f3ed9d5fd8d6a4d8c051676650388c4e8d65c3148` |
| `sources/lv_LV/lv_LV.aff` | `a11f646c6905d6c96f3218ada4a6cf84129c9e6169720ac1a17f1707940a2890` |
| `sources/et_EE/et_EE.dic` | `cd1378434aefeaa8a31f49369dbf71caf4e6340badb5c2cf7a55820933ed4f13` |
| `sources/et_EE/et_EE.aff` | `2fa53b7853762ec8c63ffa14b2d96d23433e3f2c2d3d218ad7c2461673099f95` |
| `sources/bg_BG/bg_BG.dic` | `c1d403ecf6588c3e23f9b57db2f905fda035e17c115d05736e1ce02ea17dacee` |
| `sources/bg_BG/bg_BG.aff` | `8c068e82c939f1bd138195de393c9dcc5e5401f8003fc1faf80f5e82da28ef3f` |
| `sources/be_BY/be-official.dic` | `86237db80ddf5dc68d4319abed4de709a2096835042b332cf323207c13e869cd` |
| `sources/be_BY/be-official.aff` | `0a7f8246a352e7eea61f88d44a200a277a8a5dd5b06f1d7725f16138d1b751c1` |
| `sources/sv_SE/ordlista-sv.txt` | `a306590d572ea8146da59a1299df90b830c687f6760ccaab66a9bb9ae6bb475b` |
