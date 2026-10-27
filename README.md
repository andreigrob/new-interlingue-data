# New Interlingue — word list and morpheme data

Data for New Interlingue, a reform of Interlingue (Occidental) orthography, vocabulary and grammar.

## Files (`data/`)

| File | Contents |
|---|---|
| `Interlingue_words_NEW_ORTHOGRAPHY.txt` | Every headword in the new orthography, one per line, sorted. |
| `Interlingue_words_CHANGES_old_to_new.tsv` | Dictionary word → new-orthography form, for every word whose spelling changed. |
| `morphemes_by_word.csv` | Per headword: part of speech, segmentation (`prefix-`, `base`, `-suffix`, `-linking-`, `+` compound join), typed morphemes, main base, related word, and the base's family. |
| `morpheme_index.csv` | Per morpheme: type, gloss, number of words and the words that use it. |

The rules behind the spellings and segmentations are in the *Grammar of New Interlingue* and the *Interlingue Reform Notes*.

Last ruling included: Notes §2.424 (A71, no adverbs in -o).
