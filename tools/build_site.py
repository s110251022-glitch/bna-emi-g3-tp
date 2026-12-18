#!/usr/bin/env python3
"""Daily data sync for the G3 GitHub Pages site.

Rebuilds index.html from tools/template.html + tools/seed.json + the main site's
database records (exported with the artifact db_list tool, one JSON object per line).
It only changes data: layout and features come from tools/template.html.

Usage:
  python3 -I tools/build_site.py --db /tmp/bna-db --out .
  (--db holds events.txt, weekly.txt, runs.txt, meta.txt, revenue.txt, reviews.txt)

Privacy: only review *status* is copied (no reviewer names, IDs or comments);
the reviewer-ID map in the template stays empty.
"""
import argparse, datetime, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUN_KEYS = {'id', 'started', 'finished', 'type', 'status', 'searched', 'candidates', 'kept', 'merged', 'pending'}
NEEDED = ['events', 'weekly', 'runs', 'meta', 'revenue', 'reviews']

def read_docs(path):
    """Read a db_list export: one JSON object per line with id + data. Other lines are ignored."""
    out = []
    with open(path, encoding='utf-8') as fh:
        for line in fh:
            line = line.strip()
            if not line.startswith('{'):
                i = line.find('{"')
                if i < 0: continue
                line = line[i:]
            try: d = json.loads(line)
            except Exception: continue
            if isinstance(d, dict) and 'id' in d and isinstance(d.get('data'), dict):
                x = dict(d['data']); x['id'] = d['id']; out.append(x)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', required=True); ap.add_argument('--out', required=True); ap.add_argument('--taken')
    a = ap.parse_args()
    taken = a.taken or datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime('%Y-%m-%dT%H:%M:00+08:00')
    db = {}
    for n in NEEDED:
        p = os.path.join(a.db, n + '.txt')
        if not os.path.exists(p): sys.exit(f'missing export: {p}')
        db[n] = read_docs(p)
    if len(db['events']) < 10 or len(db['reviews']) < 50 or not any(m['id'] == 'status' for m in db['meta']):
        sys.exit(f"export looks incomplete: events={len(db['events'])} reviews={len(db['reviews'])} meta={[m['id'] for m in db['meta']]}")

    seed = json.load(open(os.path.join(HERE, 'seed.json'), encoding='utf-8'))
    def merge(name, docs):
        by = {x['id']: x for x in seed.get(name, [])}
        for d in docs:
            if d.get('deleted'): by.pop(d['id'], None)
            else: by[d['id']] = d
        seed[name] = list(by.values())
    merge('events', db['events'])
    merge('weekly', db['weekly'])
    merge('runs', [{k: v for k, v in r.items() if k in RUN_KEYS} for r in db['runs']])

    f = seed['financials']; rows = {r['m']: r for r in f['monthly']['rows']}; ytd = f['monthly'].get('ytd')
    for r in db['revenue']:
        if r.get('m') and isinstance(r.get('rev'), (int, float)):
            rows[r['m']] = {k: v for k, v in r.items() if k != 'id'}
            if r.get('ytd'): ytd = r['ytd']
    f['monthly']['rows'] = sorted(rows.values(), key=lambda r: r['m'])[-18:]; f['monthly']['ytd'] = ytd

    st = [m for m in db['meta'] if m['id'] == 'status']
    seed['meta'].update({k: v for k, v in st[0].items() if k != 'id'})

    reviews = {}
    for d in db['reviews']:
        k = d['id']
        if k.startswith(('log__', 'note__')) or not d.get('status'): continue
        kind, item = (k.split('__', 1) + [''])[:2]
        reviews[k] = {'key': k, 'kind': kind, 'item': item, 'status': d['status'], 'note': ''}

    s = open(os.path.join(HERE, 'template.html'), encoding='utf-8').read()
    def rep(s, x, y):
        if s.count(x) != 1: sys.exit(f'template marker not found exactly once: {x[:60]!r}')
        return s.replace(x, y)
    if 'const RV_UID={};' not in s: sys.exit('template must keep an empty reviewer-ID map')
    s = rep(s, "live:false, dbState:'connecting', reviews:{},",
            "live:false, dbState:'snapshot', reviews:" + json.dumps(reviews, ensure_ascii=False) + ", reviewsAt:" + json.dumps(taken) + ",")
    s = rep(s, "\nboot();", "\nS.dbState='snapshot'; S.sample=false; S.revLoaded=true; render(); /* GitHub Pages: static snapshot, no database, no AI */")
    s = rep(s, 'const SEED = /*__SEED__*/null;', 'const SEED = ' + json.dumps(seed, ensure_ascii=False).replace('</', '<\\/') + ';')
    out = os.path.join(a.out, 'index.html')
    open(out, 'w', encoding='utf-8').write(s)
    from collections import Counter
    print(json.dumps({'ok': True, 'taken': taken, 'events': len(seed['events']), 'weekly': len(seed['weekly']),
                      'reviews': dict(Counter(r['status'] for r in reviews.values())), 'last_run': seed['meta'].get('last_run_at'),
                      'bytes': os.path.getsize(out)}, ensure_ascii=False))

if __name__ == '__main__':
    main()
