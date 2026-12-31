"""Trimming tasks: build the blind packet, or tally facts, leftovers and words. Offline."""
from pathlib import Path
import argparse
import json
import random
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from brevity import words  # noqa: E402
from score import unique  # noqa: E402

# Each round compares two skills. The saved original answers are used in both.
ROUNDS = {'first': ('', ('old', 'new')), 'short': ('short/', ('old', 'short'))}
LETTERS = 'ABCDEF'


def read(name):
    data = json.loads((HERE / (name + '.json')).read_text(encoding='utf8'),
                      object_pairs_hook=unique)
    if set(data) != {f'{i:02}' for i in range(1, 13)}:
        raise ValueError(name + ' needs exactly 12 task IDs')
    return data


def runs(name):
    return [f'{skill}-{n}' for skill in ROUNDS[name][1] for n in (1, 2, 3)]


def answers(name):
    data = {run: read('answers/' + run) for run in runs(name)}
    if not all(isinstance(s, str) and s.strip() for d in data.values() for s in d.values()):
        raise ValueError('blank or invalid answer')
    return data


def shuffle(name):
    key = {i: dict(zip(LETTERS, random.SystemRandom().sample(runs(name), 6))) for i in read('tasks')}
    (HERE / (ROUNDS[name][0] + 'map.json')).write_text(json.dumps(key, indent=1) + '\n', encoding='utf8')


def packet(name):
    tasks, rubric = read('tasks'), read('rubric')
    key, data = read(ROUNDS[name][0] + 'map'), answers(name)
    return {i: dict(task=tasks[i], requirements=rubric[i],
                    answers={k: data[run][i] for k, run in key[i].items()}) for i in tasks}


def tally(name='first'):
    """A task counts as kept, or as leftover, only when both reviewers say so."""
    folder, names = ROUNDS[name][0], runs(name)
    key, data = read(folder + 'map'), answers(name)
    judges = [read(folder + 'judge1'), read(folder + 'judge2')]
    letter = {i: {run: k for k, run in key[i].items()} for i in key}
    for judge in judges:
        for i, row in judge.items():
            if not set(row['fail']) | set(row['left']) <= set(LETTERS):
                raise ValueError('invalid judgment for ' + i)
    kept = {(r, i): all(letter[i][r] not in j[i]['fail'] for j in judges) for r in names for i in key}
    left = {(r, i): all(letter[i][r] in j[i]['left'] for j in judges) for r in names for i in key}
    shared = [i for i in key if all(kept[r, i] for r in names)]
    rows = {r: (sum(kept[r, i] for i in key), sum(left[r, i] for i in key),
                sum(words(data[r][i]) for i in shared)) for r in names}
    return rows, shared


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--round', choices=list(ROUNDS), default='first')
    parser.add_argument('--shuffle', action='store_true', help='draw a new secret answer map')
    parser.add_argument('--blind', action='store_true', help='print the anonymous packet')
    args = parser.parse_args()
    if args.shuffle:
        shuffle(args.round)
        return
    if args.blind:
        print(json.dumps(packet(args.round), ensure_ascii=False, indent=2))
        return
    rows, shared = tally(args.round)
    print(f'run     kept/12  leftover  words on {len(shared)} tasks all runs kept')
    for run, (kept, left, count) in rows.items():
        print(f'{run:<7} {kept:>7} {left:>9} {count:>6}')


if __name__ == '__main__':
    main()
