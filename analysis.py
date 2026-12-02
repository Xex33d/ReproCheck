import csv, json, statistics, sys
from pathlib import Path

def calculate(path):
    groups = {}
    with open(path, newline='') as f:
        for row in csv.DictReader(f):
            groups.setdefault(row['dataset'], []).append((float(row['x']), float(row['y'])))
    out = {}
    for k, pairs in sorted(groups.items()):
        x, y = zip(*pairs)
        slope, intercept = statistics.linear_regression(x, y)
        for metric, value in {'n':len(x), 'mean_x':statistics.mean(x), 'mean_y':statistics.mean(y), 'slope':slope, 'intercept':intercept, 'r':statistics.correlation(x,y)}.items():
            out[f'{k}.{metric}'] = value
    return out

if __name__ == '__main__':
    print(json.dumps(calculate(Path(sys.argv[1])), sort_keys=True, allow_nan=False))
