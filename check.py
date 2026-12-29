"""Offline integrity checks. These do not judge copy quality."""
from pathlib import Path
import re
import sys
import subprocess
import json

if not __debug__:
    raise SystemExit("Run without -O so package checks are enabled.")

root = Path(__file__).resolve().parent
skill = (root / 'skills/better-microcopy/SKILL.md').read_text(encoding='utf8')
# Only instructions should be installed, never answers, audio or research material.
assert list((root / 'skills').glob('**/SKILL.md')) == [root / 'skills/better-microcopy/SKILL.md']
assert not any(f.is_file() and f.name != 'SKILL.md' for f in (root / 'skills').rglob('*'))
assert skill.startswith('---\nname: better-microcopy\ndescription: ')
assert skill.split('---\n', 2)[2].strip() == (root / 'prompt.md').read_text(encoding='utf8').strip()
ev = root / 'evals'
for i in range(1, 13, 2):
    a, b = [(ev / 'inputs' / f'{n:02}.txt').read_text(encoding='utf8').splitlines() for n in (i, i+1)]
    assert len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1, i
    for n in (i, i+1):
        for mode in ('baseline', 'assisted'):
            assert (ev / mode / f'{n:02}.md').read_text(encoding='utf8').strip()
screens = (root / 'research/screens.md').read_text(encoding='utf8')
assert len(set(re.findall(r'https://mobbin.com/screens/([a-f0-9-]+)', screens))) == 200
for platform in ('Desktop web', 'iOS'):
    groups = [g for g in screens.split('\n## ') if g.startswith(platform)]
    names = re.findall(r'· \[([^\]]+)\]\(https://mobbin.com/', '\n'.join(groups))
    assert len(names) == len(set(names)) == 100
for doc in root.rglob('*.md'):
    for link in re.findall(r'\]\(([^)]+)\)', doc.read_text(encoding='utf8')):
        if not link.startswith(('https://', '#')):
            assert (doc.parent / link).exists(), (doc, link)
assert len({name for name in re.findall(r'· \[([^\]]+)\]\(https://mobbin.com/', screens)}) == 196
print('Verified skill and prompt, six original pairs, 200 screen references and local links.', flush=True)

if __name__ == '__main__':
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(root / 'benchmark'))
    from readers import forms
    from score import read, score

    # Pin the numbers reported in benchmark/README.md to the original ratings.
    expected = {
        'draft': [(17, 21, 5, 1), (22, 24, 2, 0), (22, 24, 2, 0)],
        'final': [(17, 24, 7, 0), (22, 23, 2, 1), (22, 24, 2, 0)],
        'short': [(21, 24, 3, 0), (24, 24, 0, 0), (24, 24, 0, 0)],
    }
    for edition, counts in expected.items():
        rows = score(edition)
        actual = [(r['base'], r['guided'], r['gain'], r['loss']) for r in rows.values()]
        assert actual == counts, (edition, actual)
    for path in (root / 'benchmark/answers').glob('*.json'):
        answers = read('answers/' + path.stem)
        localized = json.loads(answers['21'])
        assert set(localized) == {'title', 'body', 'cancel', 'action', 'close'}
        assert localized['close'].strip() and '{workspace}' in answers['21']
    same = 0
    for model in ('astra', 'sonnet', 'neon'):
        base, final = (read('answers/' + model + '-' + version) for version in ('base', 'final'))
        same += sum(base[k] == final[k] for k in base)
        assert base['13'] == base['14'] == final['13'] == final['14']
    assert same == 23
    for seed in (2812, 42):
        booklets = list(forms(seed))
        assert len(booklets) == 12
        for version, questions, key in booklets:
            assert len(questions) == len(key) == 11
            assert len({(int(row['case']) - 1) // 2 for row in key}) == 11
            assert all(set(q) == {'number', 'answer', 'context', 'question'} for q in questions)
    print('Verified benchmark totals, localized JSON and balanced reader forms.', flush=True)
    for script in ('benchmark/score.py', 'benchmark/implementation/check.py'):
        subprocess.run([sys.executable, str(root / script)], check=True)
    if (root / 'prompt.md').read_text(encoding='utf8').strip() != (root / 'benchmark/final/prompt.md').read_text(encoding='utf8').strip():
        print('The current prompt differs from the benchmark snapshot. Rerun before claiming new scores.')
