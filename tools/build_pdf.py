#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build "Interlingue (Occidental): Grammar and Dictionaries" PDF.
Compiled from freely available online sources (see Sources section in doc).
"""

from reportlab.lib.pagesizes import LETTER
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
    ListFlowable, ListItem, HRFlowable, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.pdfgen import canvas as canvas_mod

# ----------------------------------------------------------------------
# Styles
# ----------------------------------------------------------------------
styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name='DocTitle', parent=styles['Title'], fontSize=26, leading=30,
    spaceAfter=6, textColor=colors.HexColor('#0c5e64')
))
styles.add(ParagraphStyle(
    name='DocSubtitle', parent=styles['Normal'], fontSize=13, leading=17,
    alignment=TA_CENTER, textColor=colors.HexColor('#444444'), spaceAfter=4
))
styles.add(ParagraphStyle(
    name='H1', parent=styles['Heading1'], fontSize=18, leading=22,
    spaceBefore=18, spaceAfter=10, textColor=colors.HexColor('#0c5e64'),
    borderColor=colors.HexColor('#0c5e64'), borderWidth=0,
))
styles.add(ParagraphStyle(
    name='H2', parent=styles['Heading2'], fontSize=14, leading=18,
    spaceBefore=14, spaceAfter=6, textColor=colors.HexColor('#12777f')
))
styles.add(ParagraphStyle(
    name='H3', parent=styles['Heading3'], fontSize=11.5, leading=15,
    spaceBefore=10, spaceAfter=4, textColor=colors.HexColor('#1c1c1c')
))
styles.add(ParagraphStyle(
    name='Body', parent=styles['Normal'], fontSize=9.7, leading=13.6,
    alignment=TA_JUSTIFY, spaceAfter=6
))
styles.add(ParagraphStyle(
    name='BodyIE', parent=styles['Normal'], fontSize=9.7, leading=13.6,
    alignment=TA_JUSTIFY, spaceAfter=6, fontName='Helvetica-Oblique'
))
styles.add(ParagraphStyle(
    name='Small', parent=styles['Normal'], fontSize=8.3, leading=11.3,
    textColor=colors.HexColor('#555555'), spaceAfter=4
))
styles.add(ParagraphStyle(
    name='Cell', parent=styles['Normal'], fontSize=8.5, leading=11
))
styles.add(ParagraphStyle(
    name='CellB', parent=styles['Normal'], fontSize=8.5, leading=11,
    fontName='Helvetica-Bold'
))
styles.add(ParagraphStyle(
    name='CellHdr', parent=styles['Normal'], fontSize=8.7, leading=11,
    fontName='Helvetica-Bold', textColor=colors.white
))
styles.add(ParagraphStyle(
    name='TOCEntry', parent=styles['Normal'], fontSize=10.5, leading=18,
    textColor=colors.HexColor('#12777f')
))
styles.add(ParagraphStyle(
    name='SourceNote', parent=styles['Normal'], fontSize=7.8, leading=10.5,
    textColor=colors.HexColor('#777777'), spaceBefore=2, spaceAfter=10,
    fontName='Helvetica-Oblique'
))
styles.add(ParagraphStyle(
    name='Quote', parent=styles['Normal'], fontSize=9.3, leading=13,
    leftIndent=18, textColor=colors.HexColor('#333333'),
    fontName='Helvetica-Oblique', spaceAfter=8
))

TEAL = colors.HexColor('#0c5e64')
TEAL_LT = colors.HexColor('#e4f1f1')
TEAL_MD = colors.HexColor('#bcdcdc')
GREY_LT = colors.HexColor('#f4f4f4')

def P(text, style='Body'):
    return Paragraph(text, styles[style])

def source(text):
    return Paragraph('Source: ' + text, styles['SourceNote'])

def hr():
    return HRFlowable(width='100%', thickness=0.6, color=TEAL_MD, spaceBefore=2, spaceAfter=10)

def make_table(data, col_widths, header=True, small=False, zebra=True):
    """data: list of rows, each row a list of strings (already Paragraph-wrapped by caller or raw strings)."""
    rows = []
    for ridx, row in enumerate(data):
        new_row = []
        for cidx, cell in enumerate(row):
            if isinstance(cell, str):
                if header and ridx == 0:
                    new_row.append(Paragraph(cell, styles['CellHdr']))
                else:
                    new_row.append(Paragraph(cell, styles['Cell']))
            else:
                new_row.append(cell)
        rows.append(new_row)
    t = Table(rows, colWidths=col_widths, repeatRows=1 if header else 0)
    style_cmds = [
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#cccccc')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]
    if header:
        style_cmds.append(('BACKGROUND', (0, 0), (-1, 0), TEAL))
    if zebra:
        for i in range(1 if header else 0, len(rows)):
            if (i - (1 if header else 0)) % 2 == 1:
                style_cmds.append(('BACKGROUND', (0, i), (-1, i), TEAL_LT))
    t.setStyle(TableStyle(style_cmds))
    return t

# ----------------------------------------------------------------------
# Page decoration (header/footer + cover)
# ----------------------------------------------------------------------
PAGE_W, PAGE_H = LETTER

def draw_footer(c: canvas_mod.Canvas, doc):
    c.saveState()
    c.setStrokeColor(TEAL_MD)
    c.setLineWidth(0.5)
    c.line(0.75 * inch, 0.65 * inch, PAGE_W - 0.75 * inch, 0.65 * inch)
    c.setFont('Helvetica', 8)
    c.setFillColor(colors.HexColor('#777777'))
    c.drawString(0.75 * inch, 0.5 * inch, 'Interlingue (Occidental) — Grammar and Dictionaries')
    c.drawRightString(PAGE_W - 0.75 * inch, 0.5 * inch, f'{doc.page}')
    c.restoreState()

def draw_cover(c: canvas_mod.Canvas, doc):
    c.saveState()
    c.setFillColor(TEAL)
    c.rect(0, PAGE_H - 3.1 * inch, PAGE_W, 3.1 * inch, stroke=0, fill=1)
    c.setFillColor(colors.white)
    c.setFont('Helvetica-Bold', 30)
    c.drawCentredString(PAGE_W / 2, PAGE_H - 1.5 * inch, 'Interlingue')
    c.setFont('Helvetica-Oblique', 16)
    c.drawCentredString(PAGE_W / 2, PAGE_H - 1.95 * inch, '(Occidental)')
    c.setFont('Helvetica', 13)
    c.drawCentredString(PAGE_W / 2, PAGE_H - 2.55 * inch, 'Grammar and Dictionaries')
    c.setFillColor(colors.HexColor('#e4f1f1'))
    c.setFont('Helvetica', 9.5)
    c.drawCentredString(PAGE_W / 2, PAGE_H - 2.85 * inch,
                         'A compiled reference of freely available online material')
    c.restoreState()
    draw_footer(c, doc)

# ----------------------------------------------------------------------
# Document build
# ----------------------------------------------------------------------
doc = SimpleDocTemplate(
    'Interlingue_Grammar_and_Dictionaries.pdf',
    pagesize=LETTER,
    leftMargin=0.75 * inch, rightMargin=0.75 * inch,
    topMargin=0.75 * inch, bottomMargin=0.85 * inch,
    title='Interlingue (Occidental): Grammar and Dictionaries',
    author='Compiled for Andrei',
    subject='Interlingue / Occidental constructed language — grammar reference and dictionary resources',
)

story = []

# ---------------- COVER ----------------
story.append(Spacer(1, 3.6 * inch))
story.append(P('<b>Edgar de Wahl\'s international auxiliary language, created in 1922</b>', 'DocSubtitle'))
story.append(Spacer(1, 10))
story.append(P(
    'This booklet gathers, in one place, the grammar of Interlingue (originally called '
    'Occidental) and a guide to where its dictionaries live online, along with a compiled '
    'core-vocabulary reference. All content is drawn from freely available sources — '
    'Wikipedia, Wikibooks, and the community site occidental-lang.com — with attributions '
    'given throughout and collected at the end.', 'Body'
))
story.append(Spacer(1, 6))
story.append(P('Compiled September 2026', 'Small'))
story.append(PageBreak())

# ---------------- TABLE OF CONTENTS (manual) ----------------
story.append(P('Contents', 'H1'))
toc_entries = [
    '1.  About Interlingue',
    '2.  Alphabet and Pronunciation',
    '3.  Articles and Nouns',
    '4.  Pronouns',
    '5.  Adjectives and Adverbs',
    '6.  Correlatives',
    '7.  Numerals',
    '8.  Verbs',
    '9.  Prepositions',
    '10. Word Formation: De Wahl\'s Rule and Affixes',
    '11. Core Vocabulary (Compiled Mini-Dictionary)',
    '12. Where to Find Full Dictionaries and Grammars Online',
    '13. Further Reading and Texts',
    '14. Sources and Attribution',
]
for e in toc_entries:
    story.append(P(e, 'TOCEntry'))
story.append(PageBreak())

# ======================================================================
# 1. ABOUT
# ======================================================================
story.append(P('1. About Interlingue', 'H1'))
story.append(P(
    'Interlingue (ISO 639 codes <b>ie</b>, <b>ile</b>), originally called <b>Occidental</b>, is an '
    'international auxiliary language created in 1922 by Edgar de Wahl, an Estonian naval officer '
    'and linguist based in Tallinn. De Wahl sought a language that combined grammatical regularity '
    'with a naturalistic vocabulary already familiar to speakers of Western European languages, so '
    'that it would be easy to read at first sight and easy to learn to write.', 'Body'
))
story.append(P(
    'De Wahl first published the language in his magazine <i>Kosmoglott</i> in 1922; the magazine was '
    'renamed <i>Cosmoglotta</i> in 1929 and continues today, published by the Interlingue Union. The '
    'language itself was renamed from Occidental to Interlingue after the Second World War, when the '
    'name "Occidental" had become unpopular in Eastern Europe. Today the community mostly uses the '
    'original name "Occidental" again in informal contexts, alongside "Interlingue."', 'Body'
))
story.append(P(
    'Its signature feature is <b>de Wahl\'s Rule</b> (Section 10), a simple set of derivation rules that '
    'let regular word families be built from any verb root — something earlier naturalistic language '
    'projects could not do without long lists of exceptions.', 'Body'
))
story.append(source('Wikipedia, "Interlingue" and "History of Interlingue"; occidental-lang.com'))

# ======================================================================
# 2. ALPHABET
# ======================================================================
story.append(P('2. Alphabet and Pronunciation', 'H1'))
story.append(P(
    'Interlingue is written with the 26 letters of the Latin alphabet: a, b, c, d, e, f, g, h, i, j, k, '
    'l, m, n, o, p, q, r, s, t, u, v, w, x, y, z — pronounced a, be, ce, de, e, ef, ge, ha, i, jot, ka, '
    'el, em, en, o, pe, qu, er, es, te, u, ve, duplic ve, ix, ypsilon, zet.', 'Body'
))
story.append(P(
    'Accents are written on the five vowels (á, é, í, ó, ú — the acute accent is preferred, though '
    'others such as è or ê are permitted) to mark irregular stress. The general stress rule is that '
    'words are stressed on the vowel before the last consonant; a number of endings (such as -bil, -ic, '
    '-im, -ul, -um, and the adverbial -men) do not shift the stress.', 'Body'
))
story.append(source('Wikipedia, "Interlingue grammar"; Occidental Course in 10 Lessons'))

# ======================================================================
# 3. ARTICLES AND NOUNS
# ======================================================================
story.append(P('3. Articles and Nouns', 'H1'))
story.append(P(
    'Interlingue has a definite article <b>li</b> ("the") and an indefinite article <b>un</b> ("a, an"). '
    'The ending of the definite article can be modified for emphasis or clarity: <b>lo</b> (masculine), '
    '<b>la</b> (feminine), <b>lu</b> (neuter, "that which"), <b>lis</b> (plural), <b>los</b> (masculine '
    'plural), <b>las</b> (feminine plural). Of these, <b>lu</b> and <b>lis</b> are the most commonly seen '
    'in practice.', 'Body'
))
story.append(P('Grammatical endings for nouns and adjectives (used only where needed for clarity):', 'Body'))
data = [
    ['Ending', 'Use', 'Example'],
    ['-e', 'General noun ending, used to mark a word as a noun where this is needed for clarity or pronunciation',
     'capitale (capital, noun) vs. capital (capital, adjective)'],
    ['-i', 'General adjective ending, used where needed for clarity or pronunciation',
     'verdi (green, adj.) vs. verde (green, noun)'],
    ['-a', 'Marks a noun as feminine, or emphasizes the active/verbal sense of a noun',
     'anglesa (Englishwoman); un pensa (a thought, active sense)'],
    ['-o', 'Marks a noun as masculine', 'angleso (Englishman)'],
]
story.append(make_table(data, [0.7 * inch, 2.75 * inch, 2.45 * inch]))
story.append(Spacer(1, 6))
story.append(P(
    'Interlingue has no grammatical gender. The plural is formed by adding <b>-s</b> after a vowel, or '
    '<b>-es</b> after most consonants. Words ending in -c, -g, or -m add only -s to avoid awkward '
    'pronunciation changes: <i>un libre, du libres</i> (book/books); <i>un angul, tri angules</i> '
    '(angle/angles); <i>li plug, li plugs</i> (plow/plows); <i>li album, pluri albums</i> (album/albums); '
    '<i>li tram, du trams</i> (tram/trams).', 'Body'
))
story.append(source('Wikipedia, "Interlingue grammar"; Wikibooks, "Resume de gramatica de Interlingue"'))

# ======================================================================
# 4. PRONOUNS
# ======================================================================
story.append(P('4. Pronouns', 'H1'))
story.append(P('Personal pronouns have separate subject and object forms:', 'Body'))
data = [
    ['Person', 'Subject — sg.', 'Subject — pl.', 'Object — sg.', 'Object — pl.', 'Possessive — sg.', 'Possessive — pl.'],
    ['1st', 'yo', 'noi', 'me', 'nos', 'mi', 'nor'],
    ['2nd', 'tu', 'vu', 'te', 'vos', 'tui', 'vor'],
    ['3rd masc.', 'il', 'illos', 'le', 'los', 'su', 'lor'],
    ['3rd fem.', 'ella', 'ellas', 'la', 'las', 'su', 'lor'],
    ['3rd neutral', 'it', 'ili', 'it', 'les', 'su', 'lor'],
]
story.append(make_table(data, [0.75 * inch, 0.85 * inch, 0.85 * inch, 0.85 * inch, 0.85 * inch, 0.95 * inch, 0.9 * inch]))
story.append(Spacer(1, 6))
story.append(P(
    '<b>Vu</b> serves as both the formal "you" and the second-person plural. The indefinite personal '
    'pronoun ("one") is <b>on</b>. Possessive pronouns can be used with the article to mean "mine, '
    'yours," etc.: <i>li mi</i> (mine), <i>li nor</i> (ours) — and may be pluralized: <i>li mis, li '
    'nores</i>.', 'Body'
))
story.append(source('Wikipedia, "Interlingue grammar"'))

# ======================================================================
# 5. ADJECTIVES AND ADVERBS
# ======================================================================
story.append(P('5. Adjectives and Adverbs', 'H1'))
story.append(P(
    'Adjectives normally precede or follow the noun and take the optional -i ending noted above only '
    'where needed for pronunciation (<i>pigri</i>, lazy; <i>acri</i>, sharp) or clarity. When an '
    'adjective stands alone as a noun-substitute, it is pluralized like a noun.', 'Body'
))
story.append(P('<b>Comparison of adjectives:</b>', 'H3'))
data = [
    ['Degree', 'Pattern', 'Example'],
    ['Equality', 'tam ... quam', 'tam grand quam (as big as)'],
    ['Comparative (more)', 'plu ... quam', 'plu grand quam (bigger than)'],
    ['Comparative (less)', 'minu ... quam', 'minu grand quam (less big than)'],
    ['Superlative (most)', 'maxim', 'maxim grand (biggest)'],
    ['Superlative (least)', 'minim', 'minim grand (least big)'],
    ['Absolute superlative', 'tre / -issim', 'tre grand / grandissim (very big)'],
]
story.append(make_table(data, [1.5 * inch, 1.5 * inch, 2.9 * inch]))
story.append(Spacer(1, 6))
story.append(P(
    'Interlingue has <b>primary adverbs</b>, which take no special ending (<i>tre</i> — very; '
    '<i>sempre</i> — always), and <b>derived adverbs</b>, formed by adding <b>-men</b> to an adjective '
    '(<i>rapid</i> — quick, <i>rapidmen</i> — quickly; cognate with French <i>-ment</i> and Italian '
    '<i>-mente</i>). Adjectives may double as adverbs when the meaning is clear: <i>Il ha bon laborat</i> '
    '— "He has worked well."', 'Body'
))
story.append(P('Dr. F. Haas\'s 1956 classification of common adverbs by type:', 'H3'))
data = [
    ['Type', 'Common adverbs'],
    ['Manner (How?)', 'qualmen, quam, talmen, tam, alquam, nequam, solmen, apen, tot, totalmen, totmen'],
    ['Quantity (How much?)', 'quant, tant, sat, suficent, nequant, alquant, tre, tro, circa, mult, poc, sovente, plu, sempre plu, min, maxim'],
    ['Location (Where?)', 'u, ci, ta, alcú, necú, partú, supra, infra, circum, éxter, extra, intra, ínter, detra, proxim, lontan'],
    ['Time (When?)', 'quande, unquande, alquande, nequande, alor, tande, nu, strax, subitmen, just, bentost, tost, tard, sempre, ja, ancor'],
    ['Affirmation / Negation', 'yes, no, ne, ne plu, si, ya, fórsan, sin dúbite'],
]
story.append(make_table(data, [1.5 * inch, 4.4 * inch]))
story.append(source('Wikipedia, "Interlingue grammar" (adverb table after Dr. F. Haas, 1956); Wikibooks summary'))

# ======================================================================
# 6. CORRELATIVES
# ======================================================================
story.append(P('6. Correlatives', 'H1'))
story.append(P(
    'Correlatives (question / demonstrative / indefinite / negative / indeterminate / collective words) '
    'largely follow the pattern below, though — unlike in Esperanto — they were not built to a fully '
    'predetermined scheme.', 'Body'
))
data = [
    ['Meaning', 'QU- interrog./rel.', 'T- demonstr.', 'ALQU- undefined', 'NEQU- negative', '-CUNC indeterm.', 'Ø collective'],
    ['Person', 'qui (who)', 'ti (this/that)', 'alqui (someone)', 'nequi (nobody)', 'quicunc (whoever)', 'omni (all)'],
    ['Thing', 'quo (what)', 'to (that)', 'alquo (something)', 'nequo (nothing)', 'quocunc (whatever)', 'omno (all)'],
    ['Person/thing', 'quel (which)', 'tel (such)', 'alquel (any)', 'nequel (none)', 'quelcunc (whichever)', 'chascun (each)'],
    ['Quality', 'qual (what kind)', 'tal (that kind)', 'alqual (any kind)', 'nequal', 'qualcunc', '—'],
    ['Manner', 'quam (as)', 'tam (so)', 'alquam (anyhow)', 'nequam', 'quamcunc (however)', '—'],
    ['Quantity', 'quant (how many)', 'tant (so much)', 'alquant (somewhat)', 'nequant', 'quantcunc', '—'],
    ['Time', 'quande (when)', 'tande (then)', 'alquande (sometime)', 'nequande (never)', 'quandecunc', 'sempre (always)'],
    ['Place', 'u (where)', 'ci/ta (here/there)', 'alcu (somewhere)', 'necu (nowhere)', 'ucunc (anywhere)', 'partú (everywhere)'],
]
story.append(make_table(data, [0.72*inch, 0.95*inch, 0.85*inch, 0.98*inch, 0.85*inch, 0.95*inch, 0.75*inch], small=True))
story.append(Spacer(1, 6))
story.append(P(
    '<b>Alcun</b> (some) and <b>necun</b> (no, none) are the adjective forms of alquel and nequel. The '
    '-qui series has optional accusative forms in -em (quem, alquem, nequem). Correlatives take the '
    'regular plural ending (queles, tis, omnis). <b>Ci</b> and <b>ta</b> attach to ti/to to mark '
    'proximity or distance: <i>ti-ci libre</i> (this book here), <i>ti-ta libre</i> (that book there).', 'Body'
))
story.append(source('Wikipedia, "Interlingue grammar"'))

# ======================================================================
# 7. NUMERALS
# ======================================================================
story.append(P('7. Numerals', 'H1'))
data = [
    ['0', 'null'], ['1', 'un'], ['2', 'du'], ['3', 'tri'], ['4', 'quar'], ['5', 'quin'],
    ['6', 'six'], ['7', 'sett'], ['8', 'ott'], ['9', 'nin'], ['10', 'deci'],
    ['11', 'deciun'], ['12', 'decidu'], ['20', 'duant'], ['21', 'duantun'],
    ['100', 'cent'], ['101', 'centun'], ['200', 'ducent'], ['1,000', 'mill'],
    ['1,000,000', 'million'], ['1,000,000,000', 'milliarde'], ['10¹²', 'billion'],
]
rows = [['Number', 'Cardinal']]
for i in range(0, len(data), 2):
    pass
# build two-column-pair table for compactness
grid = [['Number', 'Cardinal', 'Number', 'Cardinal']]
for i in range(0, len(data), 2):
    left = data[i]
    right = data[i+1] if i+1 < len(data) else ['', '']
    grid.append([left[0], left[1], right[0], right[1]])
story.append(make_table(grid, [0.95*inch, 1.35*inch, 0.95*inch, 1.35*inch]))
story.append(Spacer(1, 8))
data2 = [
    ['Series', 'Formation', 'Examples'],
    ['Cardinal', '(base forms)', 'null, un, du, tri, quar, quin, six, sett, ott, nin, deci, deciun, decidu, duant, duantun, cent, centun, mill'],
    ['Ordinal', 'base + -ésim', 'unésim (1st), duesim (2nd), triesim (3rd), deciesim (10th), deciunesim (11th)'],
    ['Multiplicative', 'base + -uplic (-plic after vowel)', 'unuplic (single/once), duplic (double), triplic (triple), deciplic, duantuplic, centuplic, milluplic'],
    ['Collective', 'base + -ene', 'triene (a group of 3), quarene, quinene, decene, duantene, centene, millene — but: unite (a unit), pare (a pair)'],
    ['Iterative', '"vez" (time, occasion)', 'un vez (once), du vez (twice), tri vez, deci vez, cent vez, mill vez'],
]
story.append(make_table(data2, [1.05*inch, 1.85*inch, 3.7*inch]))
story.append(source('Wikibooks, "Resume de gramatica de Interlingue (Occidental)"'))

# ======================================================================
# 8. VERBS
# ======================================================================
story.append(P('8. Verbs', 'H1'))
story.append(P(
    'Verbs have three infinitive endings, <b>-ar</b>, <b>-er</b>, <b>-ir</b>, and are conjugated with a '
    'combination of endings and auxiliary verbs — there is no person or number agreement at all '
    '(<i>yo ama, tu ama, il ama</i> — I/you/he love(s)). The verb <b>esser</b> (to be) is irregular: '
    'present tense <b>es</b> (imperative <b>esse</b>).', 'Body'
))
story.append(P('<b>Simple tenses</b> (example: amar/decider/scrir — to love/decide/write):', 'H3'))
data = [
    ['Tense', 'Formation', 'Interlingue', 'English'],
    ['Infinitive', '-ar / -er / -ir', 'amar / decider / scrir', 'to love / decide / write'],
    ['Present', '-a / -e / -i', 'yo ama / decide / scri', 'I love / decide / write'],
    ['Past', 'root + -t', 'yo amat / decidet / scrit', 'I loved / decided / wrote'],
    ['Future', 'va + infinitive', 'yo va amar / decider / scrir', 'I will love / decide / write'],
    ['Conditional', 'vell + infinitive', 'yo vell amar / decider / scrir', 'I would love / decide / write'],
    ['Imperative', '-a! / -e! / -i!', 'ama! / decide! / scri!', 'love! / decide! / write! (esse! for esser)'],
]
story.append(make_table(data, [0.95*inch, 1.35*inch, 2.15*inch, 2.15*inch]))
story.append(Spacer(1, 8))
story.append(P('<b>Compound tenses and moods:</b>', 'H3'))
data = [
    ['Tense/mood', 'Formation', 'Example', 'English'],
    ['Perfect', 'ha + past (-t)', 'yo ha amat', 'I have loved'],
    ['Pluperfect', 'hat + past', 'yo hat amat', 'I had loved'],
    ['Future perfect', 'va har + past', 'yo va har amat', 'I will have loved'],
    ['Perfect conditional', 'vell har + past', 'yo vell har amat', 'I would have loved'],
    ['Future in the past', 'vat + infinitive', 'yo vat amar', 'I was going to love'],
    ['Precative', 'ples + infinitive', 'ples amar!', 'please love!'],
    ['Hortative', 'lass + infinitive', 'lass nos amar!', "let's love!"],
    ['Optative', 'mey + infinitive', 'yo mey amar', 'may I love'],
    ['Present participle', '-nt (-ient for -ir)', 'amant / scrient', 'loving / writing'],
    ['Gerund', '-nte (-iente for -ir)', 'amante / scriente', '(while) loving / writing'],
]
story.append(make_table(data, [1.25*inch, 1.3*inch, 1.55*inch, 1.5*inch]))
story.append(Spacer(1, 8))
story.append(P('<b>Notes on usage:</b>', 'H3'))
notes = [
    'The <b>subjunctive</b> does not exist as a separate form; <i>mey</i> can express it: <i>Yo vole '
    'que tu mey amar</i> — "I want you to love" (lit. "that you may love").',
    '<b>Hay</b> is a standalone verb for "there is / there are": <i>Hay du homes in li dom</i>.',
    'The <b>passive</b> is formed with esser + past participle: <i>yo es amat</i> — "I am loved." '
    '<b>Se</b> (reflexive) is often used as a shorter passive: <i>li frontieras cludet se</i> — '
    '"the borders were closed."',
    'The <b>progressive</b> (-nt form used with esser) is used less than in English and emphasizes '
    'ongoing action, often in narration: <i>Quo tu fa?</i> ("What are you doing?"), not <i>Quo tu es '
    'fant?</i>.',
    '<b>Star</b> (to stand) emphasizes completion: <i>li dom sta constructet</i> — "the house stands '
    'built." <b>Ear</b> (to go) emphasizes an action in progress: <i>li dom ea constructet</i> — '
    '"the house is being built."',
    'The <b>double negative</b> is permitted and was recommended by de Wahl for precision: <i>Yo ne ha '
    'trovat li libre ... in null loc</i> — "I didn\'t find the book anywhere."',
    'The <b>infinitive</b> can serve as a mild or impersonal imperative: <i>ne fumar</i> — "no smoking."',
]
story.append(ListFlowable([ListItem(P(n, 'Body'), leftIndent=0) for n in notes],
                          bulletType='bullet', leftIndent=14, bulletFontSize=6))
story.append(source('Wikipedia, "Interlingue grammar"; Occidental Course in 10 Lessons'))

# ======================================================================
# 9. PREPOSITIONS
# ======================================================================
story.append(P('9. Prepositions', 'H1'))
data = [
    ['Preposition', 'Meaning', 'Preposition', 'Meaning'],
    ['a, ad', 'to', 'per', 'by, through, with (means)'],
    ['ante', 'before (time/place)', 'por', 'for'],
    ['avan', 'before (place only)', 'pri', 'regarding, about'],
    ['caus (de)', 'because of', 'sub', 'under'],
    ['con', 'with', 'sur', 'on'],
    ['contra', 'against', 'til', 'until'],
    ['de', 'of, from', 'tra', 'through'],
    ['desde', 'since, for (duration)', 'trans', 'across'],
    ['ex', 'out of, from', 'vers', 'towards'],
    ['in', 'in', '', ''],
]
story.append(make_table(data, [1.15*inch, 2.05*inch, 1.15*inch, 2.05*inch]))
story.append(Spacer(1, 4))
story.append(P(
    'Examples: <i>Il dat li flores a su amata</i> — "He gave flowers to his lover"; <i>Li dom de mi '
    'patre</i> — "My father\'s house"; <i>Del/al</i> are contractions of <i>de/a + li</i>.', 'Body'
))
story.append(source('Occidental Course in 10 Lessons (occidental-lang.com)'))

# ======================================================================
# 10. WORD FORMATION
# ======================================================================
story.append(P('10. Word Formation: De Wahl\'s Rule and Affixes', 'H1'))
story.append(P(
    'Before Occidental, naturalistic constructed-language projects faced what Louis Couturat in 1903 '
    'called an antinomy: "the words that are international are not regular, and the words that are '
    'regular are not international." De Wahl\'s solution, first described in 1909, is a small rule set '
    'for deriving a verb\'s noun/adjective family from its infinitive:', 'Body'
))
rule_items = [
    'If, after removing -r or -er from the infinitive, the root ends in a <b>vowel</b>, add -t: '
    '<i>crear</i> (create) &rarr; crea<b>t</b>-, creation, creator, creativ.',
    'If the root ends in <b>-d</b> or <b>-r</b>, change it to <b>-s</b>: <i>decider</i> (decide) &rarr; '
    'deci<b>s</b>-, decision, decisiv; <i>adherer</i> (adhere) &rarr; adhe<b>s</b>-, adhesion.',
    'In all other cases (with six exceptions) the root after removing the ending is used as-is: '
    '<i>ducter</i> (lead) &rarr; duct-, duction.',
]
story.append(ListFlowable([ListItem(P(n, 'Body'), leftIndent=0) for n in rule_items],
                          bulletType='bullet', leftIndent=14, bulletFontSize=6))
story.append(P(
    'The six exceptions: <i>ceder &rarr; cess-</i> (concession), <i>seder &rarr; sess-</i> (session), '
    '<i>mover &rarr; mot-</i> (motion), <i>tener &rarr; tent-</i> (temptation), <i>verter &rarr; vers-</i> '
    '(version), <i>venir &rarr; vent-</i> (advent).', 'Body'
))
story.append(P('<b>Common prefixes and suffixes</b> (affixed to the verbal root, present theme, or perfect theme):', 'H3'))
data = [
    ['Affix', 'Meaning', 'Example'],
    ['-abil / -ibil', 'able', 'posser &rarr; possibil (possible)'],
    ['-ada / -ida', '-ade (an instance of)', 'promenar &rarr; promenada (a stroll)'],
    ['-ach-', 'pejorative', 'criticar &rarr; criticachar (whine)'],
    ['-ar', 'general verb-forming', 'sicc (dry) &rarr; siccar (to dry)'],
    ['-ard', 'pejorative agent', 'furter (steal) &rarr; furtard (thief)'],
    ['bel-', 'in-law', 'fratre (brother) &rarr; belfratre (brother-in-law)'],
    ['des-', 'cessation, un-', 'infectar &rarr; desinfectar (disinfect)'],
    ['dis-', 'separation', 'membre &rarr; dismembrar (dismember)'],
    ['-er- / -era / -ero', 'doer (agent)', 'lavar &rarr; lavere/lavera/lavero (washer)'],
    ['-ette', 'diminutive', 'dom (house) &rarr; domette (cottage)'],
    ['ex-', 'former', 'presidente &rarr; ex-presidente'],
    ['-ic', 'having the quality of', 'energie &rarr; energic (energetic)'],
    ['ín-', 'in-, un-', 'credibil &rarr; íncredibil (unbelievable)'],
    ['-ion', 'action/result of verb', 'crear &rarr; creation'],
    ['-ist', 'follower, practitioner', 'social &rarr; socialist'],
    ['-iv', 'active capacity', 'exploder &rarr; explosiv (explosive)'],
    ['-ment', 'result/means', 'experir &rarr; experiment'],
    ['mis-', 'wrongly', 'comprender &rarr; miscomprender (misunderstand)'],
    ['-ntie', '-nce/-ncy', 'tolerar &rarr; tolerantie (tolerance)'],
    ['-or', '-er/-or (agent)', 'distribuer &rarr; distributor'],
    ['-ori', '-ory', 'currer &rarr; cursori (cursory)'],
    ['per-', 'through, all the way', 'forar &rarr; perforar (perforate)'],
    ['pre-', 'before', 'historie &rarr; prehistorie'],
    ['re-', 'again, back', 'venir &rarr; revenir (return)'],
    ['-ura', '-ure', 'scrir &rarr; scritura (scripture)'],
]
story.append(make_table(data, [1.05*inch, 1.5*inch, 3.75*inch]))
story.append(source('Wikipedia, "Interlingue grammar"; Occidental Course in 10 Lessons'))

# ======================================================================
# 11. CORE VOCABULARY / MINI-DICTIONARY
# ======================================================================
story.append(PageBreak())
story.append(P('11. Core Vocabulary (Compiled Mini-Dictionary)', 'H1'))
story.append(P(
    'This is a compiled list of common, everyday Interlingue words, gathered from the grammar and '
    'course material cited throughout this booklet. It is <b>not</b> a substitute for a full '
    'dictionary — see Section 12 for searchable, comprehensive dictionaries covering many thousands '
    'of words. Interlingue vocabulary is deliberately built to already resemble English, French, '
    'Spanish, Italian, and German words, so many words not listed here can simply be recognized or '
    'derived once the affixes in Section 10 are known.', 'Body'
))

vocab_sections = [
    ("Basic words and expressions", [
        ("yes", "yes"), ("no / ne", "no / not"), ("ples", "please"), ("mersí", "thanks"),
        ("yes cert(men)", "yes, certainly"), ("totmen ne", "not at all"), ("con plesur", "with pleasure"),
        ("naturalmen", "naturally"), ("sin dúbite", "without doubt"), ("yo have", "I have"),
        ("esque...?", "(question marker, is it that...?)"), ("yo peti pardon", "I beg your pardon"),
        ("ples excusar me", "please excuse me"), ("atention!", "attention!"), ("quel damage!", "what a shame!"),
    ]),
    ("Common verbs", [
        ("esser (es)", "to be"), ("haver (ha)", "to have"), ("far / fa", "to do / make"),
        ("dever", "must, to have to"), ("voler", "to want"), ("posser", "to be able, can"),
        ("saver", "to know (a fact)"), ("venir", "to come"), ("ear / vader", "to go"),
        ("dar", "to give"), ("prender", "to take"), ("vider", "to see"), ("audir", "to hear"),
        ("dir", "to say"), ("scrir", "to write"), ("leser", "to read"), ("parlar", "to speak"),
        ("comprender", "to understand"), ("laborar", "to work"), ("amar", "to love"),
        ("esperar", "to hope"), ("trovar", "to find"), ("comprar", "to buy"), ("payar", "to pay"),
        ("retornar", "to return"), ("aportar", "to bring"), ("regardar", "to look at"),
        ("escutar", "to listen"), ("atender", "to wait"), ("existar / exister", "to exist"),
    ]),
    ("People and family", [
        ("patre", "father"), ("matre", "mother"), ("fratre", "brother"), ("sestra", "sister"),
        ("filio", "son"), ("filia", "daughter"), ("hom / home", "man / person"), ("dom", "house"),
        ("anglese", "English person"), ("angleso", "Englishman"), ("anglesa", "Englishwoman"),
    ]),
    ("Time", [
        ("témpor / témpore", "time"), ("hodie", "today"), ("hodie-ci", "this very day"),
        ("deman", "tomorrow"), ("yer", "yesterday"), ("nu", "now"), ("strax", "right away"),
        ("sempre", "always"), ("ja", "already"), ("ancor", "still, yet"), ("bentost", "soon"),
        ("tost", "soon, early"), ("tard", "late"), ("semane", "week"),
    ]),
    ("Place and direction", [
        ("loc", "place"), ("ci", "here"), ("ta", "there"), ("u", "where"), ("cité", "city"),
        ("nord", "north"), ("sud", "south"), ("est", "east"), ("west", "west"),
        ("supra", "above"), ("infra", "below"), ("intra", "inside"), ("extra", "outside"),
        ("proxim", "near"), ("lontan", "far"),
    ]),
    ("Connectors and small words", [
        ("e", "and"), ("o", "or"), ("ma", "but"), ("que", "that (conj.)"), ("si", "if"),
        ("quam", "as, like"), ("con", "with"), ("sin", "without"), ("por / pro", "for"),
        ("de", "of, from"), ("a", "to"), ("in", "in"), ("sur", "on"), ("sub", "under"),
        ("tra", "through"), ("trans", "across"), ("vers", "towards"), ("til", "until"),
        ("desde", "since"), ("tre", "very"), ("tro", "too (much)"), ("mult", "much, many"),
        ("poc", "little, few"), ("tot", "all, entirely"), ("altri", "other"), ("self", "self"),
    ]),
    ("Numbers 0-10 and ordinals (see Section 7 for full tables)", [
        ("null", "zero"), ("un / unesim", "one / first"), ("du / duesim", "two / second"),
        ("tri / triesim", "three / third"), ("quar", "four"), ("quin", "five"), ("six", "six"),
        ("sett", "seven"), ("ott", "eight"), ("nin", "nine"), ("deci", "ten"),
    ]),
]

for title, pairs in vocab_sections:
    story.append(P(title, 'H3'))
    grid = [['Interlingue', 'English', 'Interlingue', 'English']]
    for i in range(0, len(pairs), 2):
        left = pairs[i]
        right = pairs[i+1] if i+1 < len(pairs) else ('', '')
        grid.append([left[0], left[1], right[0], right[1]])
    story.append(make_table(grid, [1.35*inch, 1.85*inch, 1.35*inch, 1.85*inch]))
    story.append(Spacer(1, 6))

story.append(P(
    'For pronouns, correlatives, numerals, common adverbs, and prepositions, see Sections 4, 6, 7, 5, '
    'and 9 respectively — those tables are themselves core vocabulary.', 'Small'
))
story.append(source(
    'Compiled from: Wikipedia "Interlingue grammar"; Wikibooks "Resume de gramatica de Interlingue"; '
    'Occidental Course in 10 Lessons and the Manual de Conversation e Correspondentie (occidental-lang.com)'
))

# ======================================================================
# 12. FULL DICTIONARIES ONLINE
# ======================================================================
story.append(PageBreak())
story.append(P('12. Where to Find Full Dictionaries and Grammars Online', 'H1'))
story.append(P(
    'Interlingue does not have a single canonical modern dictionary the way major languages do, but '
    'several searchable, community-maintained resources together cover its vocabulary comprehensively. '
    'These are live tools, not static lists, so they are best used directly rather than reproduced here.', 'Body'
))

def resource_entry(title, url, desc):
    story.append(P(f'<b>{title}</b>', 'H3'))
    story.append(P(f'<link href="{url}" color="#12777f"><u>{url}</u></link>', 'Small'))
    story.append(P(desc, 'Body'))

story.append(P('Dictionaries', 'H2'))
resource_entry(
    'OcciDict — Community Dictionaries with Search',
    'https://occidental-lang.com/dictionaries/',
    'A searchable, bidirectional dictionary hosted by the community site occidental-lang.com, with '
    'English, German, Chinese, Russian, Esperanto, Spanish, Valencian, Balearic, Aragonese, Galician, '
    'and Portuguese versions, each paired against Occidental/Interlingue. Uses open, freely licensed data.'
)
resource_entry(
    'Interlingue Wiktionary',
    'http://ie.wiktionary.org',
    "Interlingue's own edition of Wiktionary, written primarily in Interlingue itself, with definitions "
    'and cross-references for its vocabulary.'
)
resource_entry(
    'English Wiktionary — Category: Interlingue language',
    'https://en.wiktionary.org/wiki/Category:Interlingue_language',
    'English Wiktionary policy keeps constructed-language terms like Interlingue out of its main '
    'namespace; Interlingue vocabulary instead lives in its Appendix namespace '
    '(Appendix:Interlingue and related pages), linked from this category.'
)
resource_entry(
    'Glosbe — Interlingue ↔ English dictionary and translation memory',
    'https://glosbe.com/ie/en',
    'A crowd-sourced dictionary and sentence-translation-memory tool; useful for seeing words used in '
    'real sentences rather than isolated glosses.'
)
resource_entry(
    'Tatoeba — Interlingue example sentences',
    'https://tatoeba.org/eng/Sentences/show_all_in/ile/none',
    'Thousands of example sentences in Interlingue paired with translations in many languages — good '
    'for seeing vocabulary and grammar used naturally.'
)

story.append(P('Grammars', 'H2'))
resource_entry(
    'Grammatica de Interlingue by Dr. Fritz Haas',
    'https://occidental-lang.com/Grammatica-de-Interlingue/',
    'The standard full reference grammar of Interlingue, written in Interlingue, covering all parts of '
    'speech across 19 chapters, with an interactive word-lookup feature on the page itself. A physical '
    'pocket-sized reprint can also be purchased through the same site.'
)
resource_entry(
    'Wikipedia — "Interlingue grammar"',
    'https://en.wikipedia.org/wiki/Interlingue_grammar',
    'A detailed English-language grammar article — the main source for Sections 2–10 of this '
    'booklet — with full citations to Cosmoglotta issues and other primary sources.'
)
resource_entry(
    'Wikibooks — "Resume de gramatica de Interlingue (Occidental)"',
    'https://ie.wikibooks.org/wiki/Resume_de_gramatica_de_Interlingue_(Occidental)',
    'A concise grammar summary written in Interlingue itself — good both as a quick reference and as '
    'reading practice.'
)
resource_entry(
    'Occidental Course in 10 Lessons (1929, updated 2019)',
    'https://occidental-lang.com/resources/OccidentalCourseIn10Lessons-EnglishTranslation.pdf',
    "De Wahl-era teaching text, translated into English, working through grammar and vocabulary lesson "
    'by lesson — the source for much of Sections 9–10 and the mini-dictionary above.'
)
resource_entry(
    'Curs de Occidental (Interlingue) by Ric Berger',
    'https://occidental-lang.com/resources/cursberger.pdf',
    'Another classic course text (PDF), written in French.'
)

story.append(source('occidental-lang.com resource listings; Wikipedia'))

# ======================================================================
# 13. FURTHER READING
# ======================================================================
story.append(PageBreak())
story.append(P('13. Further Reading and Texts', 'H1'))
story.append(P(
    'Once past the basics, the richest way to build vocabulary is to read connected text. The following '
    'are freely available online.', 'Body'
))
further = [
    ('Cosmoglotta / Cosmoglotta Comunité', 'https://occidental-lang.com/#cosmoglotta',
     "Interlingue's official periodical since 1922 (as Kosmoglott), now semiannual, plus a community "
     'spin-off; full archives back to 1922 are linked from the site.'),
    ('INTERLINGUE FOR BEGINNERS by Wilfrid E. Reeve (1966)', 'https://occidental-lang.com/interlingue-for-beginners/',
     'A classic English-language beginner course.'),
    ('The Little Prince (translation)', 'https://occidental-lang.com/LiLittPrince/',
     'A full Interlingue translation with lookup-on-highlight vocabulary help.'),
    ('The Day Boy and the Night Girl, by George MacDonald', 'https://occidental-lang.com/photogen-e-nycteris/',
     'Another translated story with the same lookup feature.'),
    ('Universal Declaration of Human Rights (Interlingue translation)',
     'https://occidental-lang.com/resources/UniversalDeclarationdelJuresHoman.pdf', ''),
    ('Interlingue Wikipedia', 'https://ie.wikipedia.org/wiki/Principal_págine',
     "A full Wikipedia edition written in Interlingue — useful both as reading practice and as a "
     'source of vocabulary in context.'),
    ('Verb Derivation Tool', 'https://occidental-lang.com/derive-from-verb/',
     'Enter any Interlingue verb and see its regular derivations applying de Wahl’s Rule automatically.'),
    ('Salute, Jonathan! — Natural Acquisition Course', 'https://en.wikibooks.org/wiki/Salute,_Jonathan!',
     'A Wikibooks course designed to teach Interlingue through graded natural reading.'),
]
for title, url, desc in further:
    story.append(P(f'<b>{title}</b>', 'H3'))
    story.append(P(f'<link href="{url}" color="#12777f"><u>{url}</u></link>', 'Small'))
    if desc:
        story.append(P(desc, 'Body'))

story.append(P('Community', 'H2'))
story.append(P(
    'The most active hub is the Occidental/Interlingue Discord, linked from occidental-lang.com, where '
    'fluent and learning speakers can check translations and answer questions. A Reddit community '
    '(r/interlingue), a Facebook group, an email list, Telegram, and Matrix channels are also linked '
    'from the same site.', 'Body'
))

# ======================================================================
# 14. SOURCES AND ATTRIBUTION
# ======================================================================
story.append(PageBreak())
story.append(P('14. Sources and Attribution', 'H1'))
story.append(P(
    'This booklet is a compilation, not original research. Grammatical explanations, tables, and '
    'examples in Sections 1–10 are drawn substantially from the Wikipedia and Wikibooks articles '
    'below, both licensed under Creative Commons Attribution-ShareAlike (CC BY-SA); the vocabulary and '
    'additional examples in Sections 9–11 are drawn from occidental-lang.com, an unofficial '
    'community site aggregating public-domain and community-contributed Occidental/Interlingue '
    'material. This document is offered for personal reference and study use.', 'Body'
))
sources_list = [
    ('Wikipedia', '"Interlingue grammar"', 'https://en.wikipedia.org/wiki/Interlingue_grammar', 'CC BY-SA 4.0'),
    ('Wikipedia', '"Interlingue"', 'https://en.wikipedia.org/wiki/Interlingue', 'CC BY-SA 4.0'),
    ('Wikipedia', '"History of Interlingue"', 'https://en.wikipedia.org/wiki/History_of_Interlingue', 'CC BY-SA 4.0'),
    ('Wikipedia', '"Comparison between Interlingue and Interlingua"',
     'https://en.wikipedia.org/wiki/Comparison_between_Interlingue_and_Interlingua', 'CC BY-SA 4.0'),
    ('Wikibooks', '"Resume de gramatica de Interlingue (Occidental)"',
     'https://ie.wikibooks.org/wiki/Resume_de_gramatica_de_Interlingue_(Occidental)', 'CC BY-SA 4.0'),
    ('occidental-lang.com', 'Home page, resource and dictionary listings',
     'https://occidental-lang.com/', 'Community site; see site for terms'),
    ('occidental-lang.com', 'Occidental Course in 10 Lessons (1929/2019 English translation)',
     'https://occidental-lang.com/resources/OccidentalCourseIn10Lessons-EnglishTranslation.pdf',
     'Historical text, republished by the community'),
    ('occidental-lang.com', 'Manual de Conversation e Correspondentie',
     'https://occidental-lang.com/Manual-de-Conversation-e-Correspondentie/', 'Community site'),
    ('Omniglot', 'Interlingue (Occidental) language, alphabet and pronunciation',
     'https://www.omniglot.com/writing/occidental.htm', 'See site for terms'),
]
data = [['Site', 'Page', 'License / note']]
for site, page, url, lic in sources_list:
    cell = Paragraph(f'{page}<br/><link href="{url}" color="#12777f"><font size=7.3>{url}</font></link>', styles['Cell'])
    data.append([site, cell, lic])
story.append(make_table(data, [1.0*inch, 3.8*inch, 1.5*inch]))
story.append(Spacer(1, 10))
story.append(P(
    'Wikipedia and Wikibooks text is reused here under the terms of CC BY-SA 4.0 '
    '(creativecommons.org/licenses/by-sa/4.0/), which requires attribution (given above and inline '
    'throughout) and requires that adaptations be shared under the same license.', 'Small'
))
story.append(P(
    'De Wahl\'s Rule, the underlying grammatical mechanism described in Section 10, was created by '
    'Edgar de Wahl and first published in the Discussiones of Peano\'s Academia pro Interlingua in 1909.',
    'Small'
))

# ----------------------------------------------------------------------
doc.build(story, onFirstPage=draw_cover, onLaterPages=draw_footer)
print('PDF built successfully.')
