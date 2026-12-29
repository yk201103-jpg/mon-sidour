# -*- coding: utf-8 -*-
"""Translittération hébreu vocalisé -> phonétique française (prononciation séfarade)."""
import re

SHVA, HPATAH, HSEGOL, HQAMATS = '\u05B0', '\u05B2', '\u05B1', '\u05B3'
HIRIQ, TSERE, SEGOL, PATAH, QAMATS = '\u05B4', '\u05B5', '\u05B6', '\u05B7', '\u05B8'
HOLAM, HOLAM2, QUBUTS, DAGESH = '\u05B9', '\u05BA', '\u05BB', '\u05BC'
SHIN, SIN, QQATAN = '\u05C1', '\u05C2', '\u05C7'
VOWELS = {SHVA: 'shva', HPATAH: 'a', HSEGOL: 'é', HQAMATS: 'o', HIRIQ: 'i', TSERE: 'é',
          SEGOL: 'é', PATAH: 'a', QAMATS: 'a', HOLAM: 'o', HOLAM2: 'o', QUBUTS: 'ou', QQATAN: 'o'}
LONG = {TSERE, HOLAM, HOLAM2, QAMATS}
CONS = {'ב': ('b', 'v'), 'כ': ('k', 'kh'), 'ך': ('k', 'kh'), 'פ': ('p', 'f'), 'ף': ('p', 'f')}
SIMPLE = {'ג': 'g', 'ד': 'd', 'ז': 'z', 'ח': "'h", 'ט': 't', 'ל': 'l', 'מ': 'm', 'ם': 'm', 'נ': 'n',
          'ן': 'n', 'ס': 's', 'צ': 'ts', 'ץ': 'ts', 'ק': 'k', 'ר': 'r', 'ת': 't', 'י': 'y', 'ו': 'v',
          'ה': 'h', 'א': '', 'ע': ''}
LETTERS = 'אבגדהוזחטיכךלמםנןסעפףצץקרשת'
MARKS = re.compile('[\u0591-\u05AF\u05BD\u05BF\u05C0\u05C4\u05C5]')
ALLMARKS = re.compile('[\u0591-\u05C7]')
PREFIX = 'ובלמכשה'
# racines où le kamats se lit « o » (kamats katan) devant un chva
QATAN_STEMS = ['חכמ', 'אזנ', 'קדש', 'קרבן', 'קרבנות', 'עני', 'גדל', 'ארכ', 'זכרנ', 'פקדנ', 'שמרה', 'עבד', 'אמנם',
               'תכנ', 'חפז', 'ישר', 'צהר', 'מרדכ', 'אהל', 'חדש', 'שרש', 'אמנ', 'ערפ', 'אכל', 'צרכ', 'גבה', 'שכב']
SILENT_AFTER_QAMATS = ['עלמ']


class U:
    __slots__ = ('c', 'v', 'dag', 'sin', 'long', 'mater')

    def __init__(s, c):
        s.c, s.v, s.dag, s.sin, s.long, s.mater = c, None, False, False, False, False


def skeleton(w):
    return ''.join(ch for ch in w if ch in LETTERS)


def divine(w):
    sk = skeleton(w)
    if len(sk) >= 5 and sk[0] == 'י' and set(sk) <= set('יהו') and sk.count('ה') == 2 and sk != 'יהוה':
        return 'Ado-naï'
    for base in ('יהוה', 'יוהווהו'):
        if sk.endswith(base):
            pre = sk[:-len(base)]
            if len(pre) <= 2 and all(p in PREFIX for p in pre):
                # forme vocalisée « Élohim » : hirik sous le vav
                tail = w[w.rfind('ו') + 1:] if base == 'יהוה' else ''
                name = 'Élohim' if (base == 'יהוה' and HIRIQ in tail and HIRIQ not in w[:w.find('ה')]) else 'Ado-naï'
                p = {'': '', 'ו': 'v', 'ל': 'l', 'ב': 'b', 'כ': 'k', 'מ': 'mé', 'ש': 'ché', 'ה': 'h',
                     'ומ': 'oumé', 'ול': 'vél', 'וב': 'ouv', 'וכ': 'oukh', 'כש': 'kéché'}.get(pre, '')
                if name == 'Élohim' and p in ('v', 'l', 'b', 'k'):
                    p += 'é'
                return p + name
    if sk == 'אדני' and QAMATS in w[w.find('נ'):]:
        return 'Ado-naï'
    return None


def parse(w):
    units = []
    for ch in w:
        if ch in LETTERS:
            units.append(U(ch))
        elif not units:
            continue
        elif ch == DAGESH:
            units[-1].dag = True
        elif ch == SIN:
            units[-1].sin = True
        elif ch in VOWELS:
            if units[-1].v is None:
                units[-1].v = ch
            elif ch in (HOLAM, HOLAM2) and units[-1].c != 'ו':
                pass
        # shin dot: default
    return units


def merge_maters(units):
    out = []
    n = len(units)
    for i, u in enumerate(units):
        prev = out[-1] if out else None
        if u.c == 'ו':
            if u.v in (HOLAM, HOLAM2) and not u.dag:
                if prev is not None and prev.v is None:
                    prev.v, prev.long = HOLAM, True
                    continue
                if prev is None:
                    u.mater = True  # « o » initial
                    out.append(u)
                    continue
            elif u.v is None and u.dag and i + 1 < n and units[i + 1].c == 'ו' and units[i + 1].v in (None, HOLAM, HOLAM2) and (units[i + 1].dag or units[i + 1].v):
                out.append(u)  # vav consonne redoublé, suivi d'un vav voyelle
                continue
            elif u.v is None and u.dag:
                if prev is not None and prev.v is None:
                    prev.v, prev.long = 'OU', True
                    continue
                u.mater = True
                u.v = 'OU'
                out.append(u)
                continue
        elif u.c == 'י' and u.v is None and not u.dag and prev is not None:
            nxt = units[i + 1] if i + 1 < n else None
            nxt_vowel_vav = nxt is not None and nxt.c == 'ו' and (
                (nxt.v in (HOLAM, HOLAM2)) or (nxt.v is None and nxt.dag))
            if not nxt_vowel_vav and prev.v in (HIRIQ, TSERE, SEGOL):
                prev.long = True
                continue
        out.append(u)
    return out


def is_qatan(sk, units, i):
    """kamats katan heuristique pour l'unité i."""
    u = units[i]
    n = len(units)
    nxt = units[i + 1] if i + 1 < n else None
    nx2 = units[i + 2] if i + 2 < n else None
    if nxt is not None and nxt.v == HQAMATS:
        return True
    if nxt is not None and nxt.v == SHVA and nx2 is not None and nx2.v == SHVA:
        return True
    return False


def word(w):
    w = MARKS.sub('', w)
    d = divine(w)
    if d:
        return d
    sk = skeleton(w)
    if not sk:
        return ''
    units = merge_maters(parse(w))
    n = len(units)
    # « kol »
    core = sk.lstrip(PREFIX) if len(sk) > 2 else sk
    kol = (sk.endswith('כל') and len(sk) <= 4 and all(c in PREFIX + 'ד' for c in sk[:-2]))
    stem_q = None
    for st in QATAN_STEMS:
        p = sk.find(st)
        if p != -1 and p <= 2:
            stem_q = (p, st)
            break
    out = []
    last_long = False  # la dernière voyelle émise est-elle longue ?
    prev_shva_silent_or_shva = False
    for i, u in enumerate(units):
        last = i == n - 1
        nxt = units[i + 1] if not last else None
        prev = units[i - 1] if i else None
        c = u.c
        # consonne
        if c in CONS:
            cons = CONS[c][0 if u.dag else 1]
        elif c == 'ש':
            cons = 's' if u.sin else 'ch'
        elif c == 'ה':
            cons = 'h'
            if u.v is None:
                cons = 'h' if (last and u.dag) else ''
        elif c == 'ו' and u.mater:
            cons = ''
        elif c == 'י' and u.v is None and not u.dag:
            # yod sans voyelle après a/o/ou
            if last or not (nxt and nxt.c == 'ו' and nxt.v is None and i + 1 == n - 1):
                cons = 'ï' if out and out[-1][-1:] in 'aou' else 'y'
            else:
                cons = ''
        else:
            cons = SIMPLE[c]
        # voyelle
        v = u.v
        vs = ''
        if v == 'OU':
            vs = 'ou'
            last_long = True
        elif v == SHVA:
            na = False
            if last:
                na = False
            elif i == 0:
                na = True
            elif nxt is not None and nxt.v == SHVA and i + 1 == n - 1:
                na = False
            elif nxt is not None and nxt.c == c:
                na = True
            elif c == 'י' and prev is not None and prev.v in (QAMATS, PATAH) and not u.dag:
                na = False
            elif i == 1 and c == 'מ' and not u.dag and prev.c == 'ה' and prev.v == PATAH:
                na = True
            elif prev is not None and prev.mater and i == 1:
                na = nxt is not None and nxt.c in 'אעה'
            elif prev is not None and prev.v == QAMATS and i + 1 == n - 1 and (
                    (nxt.c == 'נ' and nxt.v == 'OU') or (nxt.c == 'ת' and nxt.v in (QAMATS, HIRIQ))):
                na = False
            elif prev is not None and prev.v == SHVA:
                na = True
            elif nxt is not None and nxt.v == SHVA:
                na = False
            elif u.dag:
                na = True
            elif nxt is not None and nxt.c == c:
                na = True
            elif last_long:
                na = True
            vs = 'é' if na else ''
            last_long = False
        elif v is not None:
            vs = VOWELS[v]
            lg = (v in LONG) or u.long
            if v == QAMATS:
                q = is_qatan(sk, units, i)
                if kol and c == 'כ':
                    q = True
                if stem_q and nxt is not None and nxt.v == SHVA:
                    # la lettre portant le kamats est la première de la racine
                    pos = sum(1 for x in units[:i + 1]) - 1
                    if units[i].c == stem_q[1][0] and i <= stem_q[0] + 1:
                        q = True
                if c == 'ח' and 'חננו' in sk and nxt is not None and nxt.c == 'נ' and nxt.dag:
                    q = True
                if q:
                    vs, lg = 'o', False
                elif nxt is not None and nxt.v == SHVA and any(s in sk for s in SILENT_AFTER_QAMATS):
                    lg = False
            last_long = lg
        # patah furtif
        if last and v == PATAH and c in 'חעה' and n > 1 and (c != 'ה' or u.dag):
            piece = 'a' + (cons if c != 'ע' else '')
        else:
            piece = cons + vs
        # hirik après voyelle -> ï
        if piece.startswith('i') and out and out[-1][-1:] in 'aoéu':
            piece = 'ï' + piece[1:]
        if piece.startswith(('gé', 'gi')):
            piece = 'gu' + piece[1:]
        out.append(piece)
    s = ''.join(out)
    s = re.sub(r'(?<=[aéioïu])s(?=[aéioïu])', 'ss', s)
    s = s.replace('yï', 'y').replace('élhé', 'élohé')
    if sk == 'בשר' or ('בשר' in sk and SHIN not in w): s = s.replace('bachar', 'bassar').replace('vachar', 'vassar')
    return s


PUNCT = '.,:;!?׃־()[]"\'׳״–-'


def phrase(text):
    """Translittère une suite de mots hébreux en gardant la ponctuation."""
    res = []
    for tok in text.split():
        parts = re.split('(־)', tok)
        o = ''
        for p in parts:
            if p == '־':
                o += '-'
                continue
            m = re.match(r'^([^\u05D0-\u05EA]*)(.*?)([^\u05D0-\u05EA\u0591-\u05C7]*)$', p, re.S)
            lead, body, trail = m.groups()
            lead = ALLMARKS.sub('', lead)
            if '׃' in body: body = body.replace('׃', ''); trail = ':' + trail
            trail = trail.replace('׃', ':')
            o += lead + (word(body) if body else '') + trail
        o = o.replace('׃', ':')
        res.append(o)
    s = ' '.join(r for r in res if r)
    return s


if __name__ == '__main__':
    tests = """בָּרוּךְ אַתָּה יְהֹוָה אֱלֹהֵינוּ מֶלֶךְ הָעוֹלָם אֲשֶׁר קִדְּשָׁנוּ בְּמִצְוֹתָיו וְצִוָּנוּ עַל נְטִילַת יָדָיִם
שְׁמַע יִשְׂרָאֵל יְהֹוָה אֱלֹהֵינוּ יְהֹוָה אֶחָד בָּרוּךְ שֵׁם כְּבוֹד מַלְכוּתוֹ לְעוֹלָם וָעֶד
וְאָהַבְתָּ אֵת יְהֹוָה אֱלֹהֶיךָ בְּכָל־לְבָבְךָ וּבְכָל־נַפְשְׁךָ וּבְכָל־מְאֹדֶךָ
וּבְשָׁכְבְּךָ וּבְקוּמֶךָ וּלְעָבְדוֹ רוּחַ שׁוֹמֵעַ מַצְמִיחַ לִסְלֹחַ כֹּחַ אֱלוֹהַּ
יִתְגַּדַּל וְיִתְקַדַּשׁ שְׁמֵהּ רַבָּא בְּעָלְמָא דִּי בְרָא כִרְעוּתֵהּ וְיַמְלִיךְ מַלְכוּתֵהּ
אֲדֹנָי שְׂפָתַי תִּפְתָּח וּפִי יַגִּיד תְּהִלָּתֶךָ מוֹדִים אֲנַחְנוּ לָךְ עוֹשֶׂה שָׁלוֹם בִּמְרוֹמָיו
הָיוּ צִיּוֹן יְרוּשָׁלַיִם חַיִּים אֵלָיו עָלֶיךָ גִּבּוֹר הַגָּדוֹל חָכְמָה קָדְשְׁךָ בָּרְכוּ הַלְלוּיָהּ וְחָנֵּנוּ
מַשִּׁיב הָרוּחַ וּמוֹרִיד הַגֶּשֶׁם לְגָאֳלֵנוּ בְעָנְיֵנוּ יֹאמְרוּ הָאִישׁ נִסִּים מִצְרַיִם לַיהֹוָה וַיהֹוָה"""
    for l in tests.split('\n'):
        print(phrase(l))
