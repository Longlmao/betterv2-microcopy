"""Count words in answers that kept the facts, and flag wording to review. Offline."""
from pathlib import Path
import argparse
import json
import re

from score import IDS, MODELS, ROOT, ROUNDS, packet, read, unique

# 21 is a JSON file and 22 is a question to the developer, so length means little.
SKIP = {'21', '22'}
LEAD_INS = re.compile(
    r"(?:please (?:note|confirm|be aware)|note that|this (?:action )?will"
    r"|you(?: are|['’]re) about to|in order to|are you sure|something went wrong"
    r"|oops|(?:we(?: are|['’]re) )?sorry)\b", re.I)
FILLER = set('a an the this that your you it is are be will to of in on for and or'.split())


def lines(text):
    """Visible lines. The accessible name of a close icon is not visible."""
    return [s.strip() for s in text.splitlines()
            if s.strip() and not s.strip().startswith('×')]


def words(text):
    return sum(bool(re.search(r'\w', token)) for s in lines(text) for token in s.split())


def sentences(line):
    return [s for s in re.split(r'(?<=[.?!])\s+', line) if s]


def content(text):
    return set(re.findall(r'\w+', text.lower())) - FILLER


def flags(text):
    """Wording for a person to review. A flag is a prompt to look, not a failure."""
    found, shown = [], lines(text)
    for line in shown:
        found += ['lead-in: ' + s for s in sentences(line) if LEAD_INS.match(s)]
    # The last line holds the actions, and brackets hold a field value.
    for n, line in enumerate(shown[1:-1], 1):
        if line.startswith('['):
            continue
        for s in sentences(line):
            if content(s) and any(content(s) <= content(t) for t in shown[:n]):
                found.append('repeat: ' + s)
    return found


def compare(round_name):
    """Per model: tasks where both answers passed, words in each, shorter and longer."""
    key = packet(round_name)[1]
    judges = [read(round_name + '/judge' + n) for n in '12']
    first, second = ROUNDS[round_name]
    rows = {}
    for model in MODELS:
        names = [model + '-' + c for c in (first, second)]
        answers = [read('answers/' + name) for name in names]
        row = [0] * 5
        for i in sorted(IDS - SKIP):
            letters = {v: k for k, v in key[i].items()}
            if any(letters[name] in judge[i]['fail'] for name in names for judge in judges):
                continue
            a, b = (words(answer[i]) for answer in answers)
            row = [x + y for x, y in zip(row, (1, a, b, b < a, b > a))]
        rows[model] = tuple(row)
    return rows


def report(answers):
    for i in sorted(IDS - SKIP):
        for flag in flags(answers[i]):
            print(f'  {i} {flag}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--answers', type=Path,
                        help='count one new answer file, without checking its facts')
    args = parser.parse_args()
    if args.answers:
        data = json.loads(args.answers.read_text(encoding='utf8'), object_pairs_hook=unique)
        if set(data) != IDS:
            raise ValueError('answers need exactly 24 case IDs')
        print(sum(words(data[i]) for i in IDS - SKIP), 'words in 22 tasks. Facts not checked.')
        report(data)
        return
    for name, (first, _) in ROUNDS.items():
        rows = compare(name)
        rows['total'] = tuple(map(sum, zip(*rows.values())))
        print(f'{name:<8} {"tasks":>5} {first:>6}  guided  shorter  longer')
        for model, (tasks, a, b, shorter, longer) in rows.items():
            print(f'{model:<8} {tasks:>5} {a:>6} {b:>7} {shorter:>8} {longer:>7}')
    print('Wording to review')
    for path in sorted((ROOT / 'answers').glob('*.json')):
        print(path.stem)
        report(read('answers/' + path.stem))


if __name__ == '__main__':
    main()
