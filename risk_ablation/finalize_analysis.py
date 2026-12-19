"""Compute descriptive action-level diagnostics from verified online ledgers."""
import argparse
import csv
import json
from pathlib import Path
from statistics import mean


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--evidence', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    with (args.evidence / 'summary.csv').open(newline='', encoding='utf8') as stream:
        rows = list(csv.DictReader(stream))
    output = {'coverage': {}, 'stops': [], 'time_share': {}}
    all_actions = []
    for obj in ('bunny', 'dragon'):
        actions = []
        for row in rows:
            if row['object'] != obj or row['mode'] != 'risk_aware':
                continue
            events = [json.loads(line) for line in (args.evidence / row['run_id'] / 'events.jsonl').read_text(encoding='utf8').splitlines()]
            for i, event in enumerate(events):
                if event['event'] != 'admission':
                    continue
                if event['admitted']:
                    completion = events[i + 1]
                    assert completion['event'] == 'completion'
                    actions.append((completion['measured_wall_s'], event['point_s'], event['forecast_s']))
                elif event['point_s'] <= event['remaining_s']:
                    output['stops'].append(dict(object=obj, cap=int(row['cap']), repeat=int(row['repeat']),
                        remaining_s=event['remaining_s'], point_s=event['point_s'], forecast_s=event['forecast_s']))
        all_actions.extend(actions)
        output['coverage'][obj] = summarize(actions)
    output['coverage']['all'] = summarize(all_actions)
    for mode in ('fixed_q75', 'previous_residual', 'risk_aware'):
        subset = [r for r in rows if r['mode'] == mode]
        output['time_share'][mode] = sum(float(r['motion_s']) for r in subset) / sum(float(r['loop_s']) for r in subset)
    assert len(output['stops']) == 5
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + '\n', encoding='utf8')
    print(json.dumps(output, indent=2))


def summarize(actions):
    return dict(n=len(actions), point_covered=sum(w <= p for w, p, f in actions),
                margin_covered=sum(w <= f for w, p, f in actions),
                point_mae_s=mean(abs(w-p) for w, p, f in actions),
                margin_mae_s=mean(abs(w-f) for w, p, f in actions))


if __name__ == '__main__':
    main()
