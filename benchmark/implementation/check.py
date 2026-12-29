"""Offline contract checks for these English fixtures, not a general ICU parser."""
from collections import Counter
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
PLURAL = re.compile(r'\{count,\s*plural,\s*one\s*\{([^{}]*#[^{}]*)\}\s*other\s*\{([^{}]*#[^{}]*)\}\s*\}')
VARIABLE = re.compile(r'\{([a-z]+)\}')


def unique(pairs):
    data = dict(pairs)
    if len(pairs) != len(data):
        raise ValueError('duplicate translation key')
    return data


def read(path):
    return json.loads(path.read_text(encoding='utf8'), object_pairs_hook=unique)


def variables(dialog):
    text = '\n'.join(dialog.values())
    reduced = PLURAL.sub('{count}', text)
    residue = VARIABLE.sub('', reduced)
    if '{' in residue or '}' in residue:
        raise ValueError('malformed interpolation')
    return Counter(VARIABLE.findall(reduced))


def render(dialog, n):
    def plural(match):
        return match.group(1 if n == 1 else 2).replace('#', str(n))
    return [PLURAL.sub(plural, value) for value in dialog.values() if value]


def verify(data, original):
    if data.keys() != original.keys():
        raise ValueError('dialog set changed')
    for name, dialog in data.items():
        expected = original[name]
        if dialog.keys() != expected.keys() or variables(dialog) != variables(expected):
            raise ValueError('key or placeholder changed in ' + name)
        for key, value in dialog.items():
            if not isinstance(value, str) or (key != 'body' and not value.strip()):
                raise ValueError('invalid value in ' + name)
    for n in (1, 7):
        output = ' '.join(render(data['reminder'], n))
        if str(n) not in output or '{' in output or '#' in output:
            raise ValueError('unresolved plural for ' + str(n))


if __name__ == '__main__':
    original = read(ROOT / 'input/en.json')
    for model in ('astra', 'neon', 'sonnet'):
        for mode in ('base', 'guided'):
            path = ROOT / 'answers' / (model + '-' + mode + '.json')
            data = read(path)
            verify(data, original)
            print(path.stem, 'passes schema and interpolation, sharing unchanged:',
                  data['link'] == original['link'])
