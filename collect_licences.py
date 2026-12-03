#!/usr/bin/env python3
"""Streams libraries.tar (stdin) and keeps only the licence documents. Nothing else is written to disk."""
import hashlib, json, re, sys, tarfile

NAME = re.compile(r'^(copying|licen[cs]e|notice|copyright|unlicense|ofl)([._-].*)?$', re.I)
CODE = re.compile(r'\.(py|c|h|cpp|rs|js|ts|json|toml|yml|yaml|xml|sh|m4|am|in|go|java|cs|png|svg)$', re.I)


class Hashing:
    def __init__(self, f):
        self.f, self.h = f, hashlib.sha256()

    def read(self, n=-1):
        b = self.f.read(n)
        self.h.update(b)
        return b


src = Hashing(sys.stdin.buffer)
found, stages = [], {}
with tarfile.open(fileobj=src, mode='r|') as outer:
    for m in outer:
        if not (m.isfile() and m.name.endswith('.tar.xz')):
            continue
        stage = m.name.rsplit('/', 1)[-1][:-len('.tar.xz')]
        stages[stage] = 0
        with tarfile.open(fileobj=outer.extractfile(m), mode='r|xz') as inner:
            for i in inner:
                parts = [p for p in i.name.split('/') if p not in ('', '.')]
                if not (i.isfile() and parts and i.size < 300_000):
                    continue
                base = parts[-1]
                in_licence_dir = len(parts) > 1 and parts[-2].lower() in ('licenses', 'licences')
                if (NAME.match(base) or in_licence_dir) and not CODE.search(base):
                    text = inner.extractfile(i).read().decode('utf-8', 'replace')
                    found.append({'stage': stage, 'path': '/'.join(parts), 'text': text})
                    stages[stage] += 1
        print(stage, stages[stage], file=sys.stderr, flush=True)
while src.read(1 << 20):
    pass
json.dump({'sha256': src.h.hexdigest(), 'stages': stages, 'files': found}, sys.stdout)
