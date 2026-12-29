"""Generate 12 balanced, anonymous reading forms and a private facilitator key."""
from collections import Counter
from pathlib import Path
import argparse
import json
import random

from score import MODELS, read

# Each prompt asks for a prediction without supplying the outcome.
PAIRS = [
    (1, 'You are in Personal, looking at a workspace invitation.',
     'When would you get access and when could others see your profile? Who pays, who owns your notes and when can admins see drafts?'),
    (3, 'You opened the workspace policy on saved drafts.',
     'Who owns a saved draft? Who can read it now, during suspension and after you leave?'),
    (5, 'You selected some text in a clipboard manager. Other commands use an ellipsis when a choice follows.',
     'What happens as soon as you choose this command?'),
    (7, 'You are reviewing a file action.',
     'What happens to the file? How, if at all, could you get it back?'),
    (9, 'Your Pro subscription is paid through January 31.',
     'If you confirm, when will access end? What renews, gets refunded or still needs to be paid?'),
    (11, 'You pressed Send on a message.',
     'Where is the message now? What can you still do, and for how long?'),
    (13, 'You are editing a folder. Brackets mark the selected text.',
     'What can you change here, and how do you apply that change?'),
    (15, 'You opened Projects.',
     'Why is this view empty? What would you try next?'),
    (17, 'A customer table has 280 matches and 4 checked rows. Email is hidden.',
     'How many customers and which fields will leave the app? How will you receive the file and how long can you get it?'),
    (19, 'You pressed Save while editing a shared file.',
     'Where are your edits now? What will the available action do to the other version?'),
    (23, 'Jo currently has a free Viewer seat in Studio.',
     'What would change for Jo and for your bill? What can Jo do afterward?'),
]


def forms(seed=2812):
    runs = [m + '-' + c for m in MODELS for c in ('base', 'final')]
    answers = {run: read('answers/' + run) for run in runs}
    rubric = read('rubric')
    rng = random.Random(seed)
    offsets = rng.sample(range(12), len(PAIRS))
    counts = Counter()
    for index in range(12):
        items, key = [], []
        for offset, (start, context, question) in zip(offsets, PAIRS):
            slot = (index + offset) % 12
            case = f'{start + slot // 6:02}'
            run = runs[slot % 6]
            counts[case, run] += 1
            items.append((dict(context=context, answer=answers[run][case], question=question),
                          dict(case=case, run=run, criteria=rubric[case])))
        rng.shuffle(items)
        for i, (item, record) in enumerate(items, 1):
            item['number'] = record['number'] = i
            key.append(record)
        yield f'{index + 1:02}', [a for a, _ in items], key
    if len(counts) != 132 or set(counts.values()) != {1}:
        raise ValueError('unbalanced reading forms')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', type=Path, help='a new folder outside the repository')
    parser.add_argument('--seed', type=int, default=2812)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    key = {}
    for version, items, mapping in forms(args.seed):
        key[version] = mapping
        out = ['# What happens next?', 'Form ' + version,
               'Read one screen at a time. Write your prediction and the words that led you to it. '
               'If you cannot tell, say what is missing. Use no personal data.']
        for item in items:
            out.extend(['## Screen ' + str(item['number']), item['context'],
                        '> ' + item['answer'].replace('\n', '  \n> '), item['question'],
                        'Prediction', 'Words that helped or confused you'])
        (args.output / ('form-' + version + '.md')).write_text('\n\n'.join(out) + '\n', encoding='utf8')
    (args.output / 'facilitator-only.json').write_text(
        json.dumps(key, indent=2, ensure_ascii=False) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
