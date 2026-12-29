# -*- coding: utf-8 -*-
import json, re, sys
from translit import phrase, skeleton, MARKS
D = json.load(open('he.json'))['text']
NIK = re.compile('[\u05B0-\u05BC\u05C1\u05C2\u05C7]')
TEAMIM = re.compile('[\u0591-\u05AF\u05BD\u05BF\u05C0\u05C4\u05C5]')
ETNAHTA, ZAQEF = '\u0591', '\u0594'
UNKNOWN = {}

RUB = {
 'בקיץ': 'En été', 'בחורף': 'En hiver', 'ואומר החזן': "L'officiant", 'ועונים הקהל': "L'assemblée répond",
 'וחוזר החזן': "L'officiant répète", 'בלחש': 'À voix basse', 'ואומר בלחש': 'À voix basse',
 'בעשרת ימי תשובה אומרים': 'Pendant les dix jours de pénitence', 'בעשרת ימי תשובה אומר': 'Pendant les dix jours de pénitence',
 'ועונים אמן': 'On répond : Amen', 'ועונים כן יהי רצון': 'On répond : Ken yéhi ratson',
 'אומרים': "L'officiant", 'והקהל עונים': "L'assemblée répond", 'וחוזרים': "L'officiant répète",
 'ואומר העולה': 'Celui qui monte à la Torah', 'וחוזר העולה': 'Il répète',
 'בראש חדש': "À Roch 'Hodech", 'בחוה"מ פסח': "À 'Hol hamoed Pessa'h", 'בחוה"מ סוכות': "À 'Hol hamoed Souccot",
 'בחנוכה אומרים': "À 'Hanouka", 'בפורים אומרים': 'À Pourim',
}
RUB.update(json.load(open('rub_extra.json')) if __import__('os').path.exists('rub_extra.json') else {})

def norm_name(w):
    sk = skeleton(w)
    if sk == 'יהוה' or (len(sk) >= 5 and sk[0] == 'י' and set(sk) <= set('יהו') and sk.count('ה') == 2):
        core = TEAMIM.sub('', w)
        tail = core[core.rfind('ו')+1:]
        if '\u05B4' in tail and sk == 'יהוה':
            return w
        m = re.match(r'^(.*?)([^\u05D0-\u05EA\u0591-\u05C7]*)$', w, re.S)
        return 'יְהֹוָה' + m.group(2)
    return w

def clean_he(words):
    out = []
    for w in words:
        w = norm_name(w)
        w = TEAMIM.sub('', w).replace('׃', ':')
        if w: out.append(w)
    return ' '.join(out)

def split_lines(words):
    """words: liste de mots vocalisés (avec téamim). Retourne des lignes."""
    lines, cur = [], []
    for w in words:
        if w == '\n':
            if cur: lines.append(cur); cur = []
            continue
        cur.append(w)
        n = len(cur)
        end = re.search(r'[.:;!?׃]["\']?$', w)
        comma = w.endswith(',')
        if end and n >= 2: lines.append(cur); cur = []
        elif comma and n >= 3: lines.append(cur); cur = []
        elif ETNAHTA in w and n >= 3: lines.append(cur); cur = []
        elif ZAQEF in w and n >= 6: lines.append(cur); cur = []
        elif n >= 9: lines.append(cur); cur = []
    if cur:
        if lines and len(cur) == 1 and len(lines[-1]) < 9: lines[-1] += cur
        else: lines.append(cur)
    return lines

def tokens(html):
    """-> liste de (mot, small:bool)"""
    html = html.replace('\u2009', ' ').replace('\u00a0', ' ').replace('\ufb2a', 'ש\u05c1').replace('\u200d', '').replace('\u200f', '')
    html = re.sub(r'(?<=[\u0591-\u05ea])-(?=[\u05d0-\u05ea])', '־', html)
    html = re.sub(r'</?(big|b)>', '', html).replace('<br>', ' \n ').replace('\t', ' ').replace('׀', ' ').replace('|', ' ')
    depth, out = 0, []
    for part in re.split(r'(<[^>]+>)', html):
        if part == '<small>': depth += 1
        elif part == '</small>': depth -= 1
        elif part.startswith('<'): continue
        else:
            for w in part.split(' '):
                if w == '\n': out.append(('\n', depth > 0))
                elif w.strip(): out.append((w.strip(), depth > 0))
    return out

def seg_lines(html, where):
    toks = tokens(html)
    runs = []  # (kind, small, [words])  kind: 'v' vocalisé, 'r' rubrique
    for w, sm in toks:
        if w == '\n':
            if runs and runs[-1][0] == 'v': runs[-1][2].append('\n')
            continue
        voc = bool(NIK.search(w))
        if not voc and not re.search('[\u05D0-\u05EA]', w):
            # ponctuation seule
            if runs: runs[-1][2].append(w) if runs[-1][0]=='r' else None
            continue
        kind = 'v' if voc else 'r'
        if runs and runs[-1][0] == kind and runs[-1][1] == sm: runs[-1][2].append(w)
        else: runs.append([kind, sm, [w]])
    lines = []
    allsmall = all(r[1] for r in runs) if runs else False
    drop_next = False
    # retirer les variantes féminines puis recoller les morceaux
    r2, skip = [], False
    for r in runs:
        if r[0] == 'r' and RUB.get(' '.join(r[2]).strip(' :.,()[]')) == 'DROP': skip = True; continue
        if skip and r[0] == 'v' and r[1]: skip = False; continue
        skip = False
        if r2 and r2[-1][0] == r[0] == 'v' and r2[-1][1] == r[1]: r2[-1][2] += r[2]
        else: r2.append(r)
    runs = r2
    for kind, sm, ws in runs:
        if kind == 'r':
            key = ' '.join(ws).strip(' :.,()[]')
            key = re.sub(r'\s+', ' ', key)
            if re.match(r'^\(?(תהילים|תהלים|שמות|דברים|במדבר|דניאל|בא"ח|אב"ג|קר"ע|נג"ד|בט"ר|חק"ב|יג"ל|שק"ו)', key) or len(key) <= 1:
                continue
            fr = RUB.get(key)
            if fr is None:
                for kk, vv in RUB.items():
                    if len(kk) >= 9 and key.startswith(kk): fr = vv; break
            if fr is None:
                UNKNOWN.setdefault(key, where)
                continue
            if fr == 'DROP': drop_next = True; continue
            if fr: lines.append([None, fr, 'r'])
        else:
            if drop_next and sm:
                drop_next = False; continue
            drop_next = False
            for ln in split_lines(ws):
                he = clean_he(ln)
                tr = phrase(' '.join(TEAMIM.sub('', w) for w in ln))
                tr = tr[:1].upper() + tr[1:]
                lines.append([he, tr, 'v' if (sm and not allsmall) else ''])
    return lines

exec(open('config.py').read())

out = []
for sid, stitle, she, when, parts, grp in SERVICES:
    P = []
    for p in parts:
        segs = []
        for (path, a, b) in p['src']:
            node = D
            for k in path: node = node[k]
            if a == b == 0 or p.get('minyan') and p['t'].startswith('Lecture de la Torah') and path[0] == 'Shabbat Shacharit': continue
            for i in range(a, b + 1):
                m = p.get('marks', {}).get(i, {})
                if m.get('c') == 'skip': 
                    if m.get('n'): segs.append({'n': m['n'], 'L': []})
                    continue
                raw = node[i]
                pure_r = not NIK.search(raw)
                L = [] if pure_r else seg_lines(raw, '%s/%s/%d' % (sid, path[-1], i))
                if pure_r and not m.get('n'): continue
                s = {'L': L}
                for k in ('c', 'l', 'n', 'hd', 'end', 'se'):
                    if m.get(k): s[k] = m[k]
                segs.append(s)
        P.append({'t': p['t'], 'he': p.get('he', ''), 'ess': p.get('ess', False), 'min': p.get('minyan', False),
                  'intro': p.get('intro', ''), 'req': p.get('req', ''), 'tot': p.get('tot', 19), 'steps': p.get('steps', []), 'pos': p.get('pos', ''), 'k': p.get('k', ''), 'segs': segs})
    out.append({'id': sid, 't': stitle, 'he': she, 'when': when, 'g': grp, 'parts': P})
json.dump(out, open('../data.json', 'w'), ensure_ascii=False, separators=(',', ':'))
import os
print('data.json', os.path.getsize('../data.json'))
json.dump(UNKNOWN, open('unknown.json', 'w'), ensure_ascii=False, indent=0)
print('rubriques inconnues:', len(UNKNOWN))
