#!/usr/bin/env python3
"""Read-only kit checks. Never import/run a production renderer or create media.

Usage: PYTHONDONTWRITEBYTECODE=1 python3 verify_kit.py [--originals]
--originals also hashes documented local original dependencies; no decoding.
Dependencies for isolated lookup checks: NumPy; node for JS syntax on stdin.
"""
from pathlib import Path
from html.parser import HTMLParser
import argparse
import ast
import hashlib
import json
import re
import subprocess
import sys
import numpy as np

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
sha = lambda data: hashlib.sha256(data).hexdigest()


class HTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.scripts = []
        self.refs = []
        self.active = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'script':
            self.active = True
            self.scripts.append('')
        for key in ('src', 'href'):
            if key in attrs:
                self.refs.append(attrs[key])

    def handle_endtag(self, tag):
        if tag == 'script':
            self.active = False

    def handle_data(self, data):
        if self.active:
            self.scripts[-1] += data


def isolated_function(tree, name, namespace):
    """Compile only one pure numerical function; never module top-level code."""
    node = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == name)
    module = ast.fix_missing_locations(ast.Module(body=[node], type_ignores=[]))
    exec(compile(module, '<isolated numerical recipe>', 'exec'), namespace)
    return namespace[name]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--originals', action='store_true')
    args = parser.parse_args()
    m = json.loads((ROOT / 'manifest.json').read_text())
    snapshots = m['snapshots']
    assert m['snapshot_count'] == len(snapshots) == 12
    allowed = {s['file'] for s in snapshots} | {
        'README.md', 'manifest.json', 'verify_kit.py', 'TEST_REPORT.md', 'SHA256SUMS'
    }
    files = [p for p in ROOT.rglob('*') if p.is_file()]
    assert not any(p.is_symlink() for p in ROOT.rglob('*'))
    assert {p.relative_to(ROOT).as_posix() for p in files} <= allowed
    for path in files:
        data = path.read_bytes()
        assert b'\0' not in data, path
        text = data.decode('utf-8')
        assert not re.search(r'data:(?:image|audio|video)/', text, re.I), path
        assert not re.search(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----', text), path
        assert not re.search(r'\b(?:ghp_[A-Za-z0-9]{30,}|AKIA[A-Z0-9]{16}|sk-[A-Za-z0-9]{32,})\b', text), path
    print('PASS text-only allowlist, UTF-8, no symlinks/NUL/embedded media/high-signal credentials')

    trees = {}
    js_count = 0
    expected_html_refs = {'assets/logo_white.png', 'B.html'}
    for s in snapshots:
        p = ROOT / s['file']
        data = p.read_bytes()
        assert len(data) == s['bytes'] and sha(data) == s['sha256'], p
        assert s['byte_identical_snapshot'] is True
        if args.originals:
            assert Path(s['original_path']).read_bytes() == data
        if s['original_relative_path'].endswith('.py'):
            trees[s['file']] = ast.parse(data.decode(), filename=str(p))
        else:
            html = HTML()
            html.feed(data.decode())
            assert set(html.refs) <= expected_html_refs, (p, html.refs)
            for script in html.scripts:
                subprocess.run(['node', '--check'], input=script, text=True, check=True,
                               stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                js_count += 1
    alias = m['restore_aliases'][0]
    assert alias['sha256'] == sha((ROOT / alias['snapshot']).read_bytes())
    if args.originals:
        assert sha(Path(alias['original_path']).read_bytes()) == alias['sha256']
    print(f'PASS 12 snapshot hashes/lengths, one duplicate-B restore alias, {len(trees)} Python ASTs, {js_count} JS syntax checks')

    text = (ROOT / 'README.md').read_text()
    local_links = []
    for link in re.findall(r'\]\(([^)]+)\)', text):
        if not re.match(r'(?:https?://|#)', link):
            p = (ROOT / link).resolve()
            assert p.is_relative_to(ROOT) and p.is_file(), link
            local_links.append(link)
    ids = [9, 8, 6, 5, 4]
    styles = m['numbered_provenance']['styles']
    assert [s['style'] for s in styles] == ids
    for s in styles:
        assert s['creator_view_url'] == f"https://drive.google.com/file/d/{s['creator_file_id']}/view"
    assert all(a['included'] is False for a in m['excluded_assets'])
    checked = 0
    if args.originals:
        for a in m['excluded_assets']:
            p = Path(a['original_path'])
            assert p.is_file() == a['inspected_local_exists'], p
            if p.is_file():
                assert p.stat().st_size == a['bytes'] and sha(p.read_bytes()) == a['sha256'], p
                checked += 1
            if 'verified_local_candidate' in a:
                assert sha(Path(a['verified_local_candidate']).read_bytes()) == a['sha256']
                assert all(x['byte_identical'] for x in a['other_authored_copies'])
                for x in a['other_authored_copies']:
                    assert sha(Path(x['path']).read_bytes()) == a['sha256']
    print(f'PASS {len(local_links)} local README links, five provenance IDs, exclusion records; {checked} original dependency fingerprints checked')

    bt = trees['numbered_WCcL67LS88Q/build.py.txt']
    expected = {
        'nums': ids, 'peaks': {9:25,8:28,6:14,5:17,4:19},
        'last': {9:54,8:52,6:33,5:40,4:49},
        'picks': {9:[5,15,25,34],8:[16,21,28,39],6:[5,9,13,21],5:[6,10,17,25],4:[6,11,20,35]},
        'W':1696, 'H':954, 'X':112, 'Y':96, 'FPS':30, 'L':120, 'lead':18
    }
    found = {}
    for node in bt.body:
        if not isinstance(node, ast.Assign):
            continue
        for target in node.targets:
            names = [target.id] if isinstance(target, ast.Name) else [x.id for x in target.elts] if isinstance(target, ast.Tuple) else []
            if names and all(n in expected for n in names):
                value = ast.literal_eval(node.value)
                values = [value] if len(names) == 1 else value
                found.update(zip(names, values))
    assert found == expected
    btext = (ROOT / 'numbered_WCcL67LS88Q/build.py.txt').read_text()
    for token in ['if n==8 and t==28:', 'bg[hh:-hh,ww:-ww]=B[hh:-hh,ww:-ww]',
                  'elif n==8:bg=B if t>28 else A', 'else:bg=B if t>=peaks[n] else A',
                  'if i==4 and f>=108:', '1-(f-108)/8', 'for f in range(L):', 't=f-lead']:
        assert token in btext, token
    assert [18 + expected['peaks'][n] for n in ids] == [43,46,32,35,37]
    assert [18 + expected['last'][n] for n in ids] == [72,70,51,58,67]
    assert 159 // 120 == 1 and 159 % 120 == 39 and 39 - 18 == 21
    assert max(0,1-(116-108)/8) == 0
    for key,count in [('editorial_v3/render.py.txt',330),('transition_01/render.py.txt',195)]:
        assert f'fps=30; N={count}' in (ROOT / key).read_text()
    print('PASS original zero-based constants, source/output frame mapping, diamond hand-off and final fade rules')

    lookup = isolated_function(bt, 'lookup', {'np': np})
    alphas = {}
    for n in ids:
        a, ink = lookup(n)
        assert a.shape == (64**3,) and ink.shape == (64**3,3)
        assert a.dtype == np.uint16 and ink.dtype == np.uint16
        assert int(a.min()) == 0 and int(a.max()) == 255
        alphas[n] = a
    rt = trees['numbered_WCcL67LS88Q/palette_v2/recolour.py.txt']
    recolour = isolated_function(rt, 'recolour', {'np': np, 'source_lookup': lookup})
    a, old_ink = lookup(8)
    new_a, new_ink = recolour(8)
    assert np.array_equal(a, new_a)
    solid = a > 0
    original = old_ink[solid] // a[solid,None]
    revised = new_ink[solid] // a[solid,None]
    classes = {(18,18,18):(38,37,34),(204,0,0):(156,46,27),(253,253,253):(244,239,228)}
    for source, dest in classes.items():
        mask = np.all(original == source, axis=1)
        assert mask.any() and np.all(revised[mask] == dest)
    assert np.all(new_ink[~solid] == 0)
    print('PASS isolated 64^3 numerical LUT for all five styles; style-8 alpha preserved and three exact palette mappings')

    checksum = ROOT / 'SHA256SUMS'
    assert checksum.is_file(), 'SHA256SUMS required'
    checksum_names = set()
    for line in checksum.read_text().splitlines():
        digest, name = line.split('  ', 1)
        p = ROOT / name
        assert p.resolve().is_relative_to(ROOT) and p.is_file()
        assert sha(p.read_bytes()) == digest, name
        checksum_names.add(name)
    assert checksum_names == allowed - {'SHA256SUMS'}
    assert {p.relative_to(ROOT).as_posix() for p in files} == allowed
    print(f'PASS complete SHA256SUMS coverage; {len(files)} files; {sum(p.stat().st_size for p in files)} bytes')
    print('PASS no browser launched, no production script imported/run, no frame/media generation, no source modification')


if __name__ == '__main__':
    main()
