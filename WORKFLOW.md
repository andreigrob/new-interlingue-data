# Working on New Interlingue

How the reform is maintained, so that any new session (or person) can pick it up.

## The documents

The four documents live on claude.ai as editable docs. `docs/` holds Markdown exports of them, refreshed when the repository is updated.

| Document | claude.ai link | Export |
|---|---|---|
| Grammar of New Interlingue | https://claude.ai/artifact/3fvPJLNTCEjFS4ckmHNobP | `docs/Grammar_of_New_Interlingue.md` |
| Interlingue Reform Notes | https://claude.ai/artifact/P5WCTwGaySBCnkrLQiamdM | `docs/Interlingue_Reform_Notes.md` |
| Grammatical Words of New Interlingue | https://claude.ai/artifact/PjbPZ8GfDxGXQtAJPNn89E | `docs/Grammatical_Words_of_New_Interlingue.md` |
| Interlingua Comparison | https://claude.ai/artifact/XS1CDz6nZo6oZctu3rB3WU | `docs/Interlingua_Comparison.md` |

- **Grammar**: the current rules, numbered by section (1.1, 1.3a, 12.14 …).
- **Reform Notes**: the decision log. Every ruling is a numbered entry (§2.xxx), appended at the end, saying what changed and which Grammar sections were updated.
- **Grammatical Words**: function words by type with English meanings and Grammar sections; kept in sync with each ruling.
- **Interlingua Comparison**: compares Gode–Blair's *Grammatica de Interlingua* with New Interlingue. Items A1–A78, B1–B62, C1–C59, D1–D90; F (missing words), G (words to add), H (meaning differences). Each item lists options; a ruled item ends with **Ruled: … (Grammar x, Notes 2.xxx).**

## Rulings

Rulings are given tersely by item label and option, e.g. `A27 1.`, `A46 Both`, or as a short rule ("rhym.", "Not when there is '."). For each ruling:

1. Read the item in the Comparison doc.
2. Change the word list if the ruling affects spellings or headwords (see below).
3. Update the Grammar (edit the relevant section, or add a new one).
4. Append a Notes entry `### 2.xxx Title (item)` after the last one.
5. Update Grammatical Words if a function word changes.
6. Mark the item **Ruled** in the Comparison doc.
7. Reply briefly: what changed, which sections, any judgement calls made.

Standing rule: no combined grammar or dictionary synthesis until all source uploads are done.

## The word list (`data/`)

| File | Contents |
|---|---|
| `Interlingue_words_NEW_ORTHOGRAPHY.txt` | All headwords in the new orthography, sorted. |
| `Interlingue_words_CHANGES_old_to_new.tsv` | Original dictionary word → new form, for every changed word. |
| `morphemes_by_word.csv` | Part of speech and segmentation of every headword. |
| `morpheme_index.csv` | Every morpheme with its type and the words using it. |

Segmentation notation: `prefix-`, `base`, `-suffix`, `-linking-`, `+` between compound parts. Apostrophe forms keep their apostrophe inside the morpheme (`né'`, `alj'`, `a'`).

Each ruling that changes words also produces a small change file `changes/Interlingue_words_<NAME>.tsv` (key, old, new, pos, note) listing exactly what it changed.

### Note on tooling

The original pipeline (a Python pickle of all entries, a table of fixed segmentations, and regeneration scripts) was lost when the working environment was reset after Notes §2.423. The files in `data/` are the authoritative state; later changes are made directly to them.
