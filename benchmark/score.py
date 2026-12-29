"""Reconstruct the blind packets or rescore the archived judgments with Python 3."""
from pathlib import Path
from collections import Counter
import argparse
import json

ROOT = Path(__file__).resolve().parent
MODELS = ('sonnet', 'neon', 'astra')
IDS = {f'{i:02}' for i in range(1, 25)}
LETTERS = set('ABCDEF')
ROUNDS = {'draft': ('base', 'skill'), 'final': ('base', 'final'), 'short': ('short', 'final')}


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('duplicate key')
    return obj


def read(name):
    data = json.loads((ROOT / (name + '.json')).read_text(encoding='utf8'),
                      object_pairs_hook=unique)
    if set(data) != IDS:
        raise ValueError(name + ' needs exactly 24 case IDs')
    return data


def packet(round_name):
    conditions = ROUNDS[round_name]
    tasks, rubric = read('tasks'), read('rubric')
    key = read(round_name + '/private-map')
    answers = {m+'-'+c: read('answers/'+m+'-'+c)
               for m in MODELS for c in conditions}
    blind = {}
    for i in sorted(tasks):
        if set(key[i]) != LETTERS or set(key[i].values()) != set(answers):
            raise ValueError('invalid answer map for ' + i)
        options = {k: answers[v][i] for k, v in key[i].items()}
        if not all(isinstance(s, str) and s.strip() for s in
                   [tasks[i], rubric[i], *options.values()]):
            raise ValueError('blank or invalid text in ' + i)
        blind[i] = dict(task=tasks[i], requirements=rubric[i], answers=options)
    return blind, key


def score(round_name):
    questions, key = packet(round_name)
    judges = [read(round_name + '/judge' + n) for n in '12']
    results = {m: Counter() for m in MODELS}
    for i in questions:
        for judge in judges:
            row = judge[i]
            if (not isinstance(row['fail'], dict)
                    or not set(row['fail']) <= LETTERS
                    or not isinstance(row['preferred'], list)
                    or not set(row['preferred']) <= LETTERS - set(row['fail'])):
                raise ValueError('invalid judgment for ' + i)
        passes = {}
        for letter, answer in key[i].items():
            model, raw = answer.split('-')
            mode = 'base' if raw == ROUNDS[round_name][0] else 'guided'
            count = sum(letter not in j[i]['fail'] for j in judges)
            results[model][mode] += count == 2
            results[model][mode + '_split'] += count == 1
            passes[model, mode] = count == 2
        for model in MODELS:
            delta = int(passes[model, 'guided']) - int(passes[model, 'base'])
            results[model][{1:'gain', -1:'loss', 0:'same'}[delta]] += 1
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--blind', choices=list(ROUNDS),
                        help='write the specified anonymous packet to stdout')
    args = parser.parse_args()
    if args.blind:
        print(json.dumps(packet(args.blind)[0], ensure_ascii=False, indent=2))
        return
    for name in ROUNDS:
        results = score(name)
        print(f"{name:<8} {ROUNDS[name][0]:>5}  guided   gains  losses   splits (first/guided)")
        results['total'] = sum(results.values(), Counter())
        for model, r in results.items():
            print(f"{model:<8} {r['base']:>5} {r['guided']:>7} {r['gain']:>7}"
                  f" {r['loss']:>7}   {r['base_split']}/{r['guided_split']}")


if __name__ == '__main__':
    main()
