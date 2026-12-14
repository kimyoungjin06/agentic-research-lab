"""Reproduce a synthetic cooling model without overwriting the published copy."""
import csv
import hashlib
import json
import math
from pathlib import Path


def fit(raw):
    header, *rows = csv.reader(raw.decode().splitlines())
    if header != ['time_s', 'temperature_C']:
        raise ValueError('time_s,temperature_C 단위를 확인하세요')
    points = [(float(t), float(y)) for t, y in rows]
    ambient = 20
    if [t for t, _ in points] != [0, 60, 120, 180] or any(
            not math.isfinite(y) or y <= ambient for _, y in points):
        raise ValueError('합성 자료의 시각과 온도를 확인하세요')
    train = points[:-1]
    initial = train[0][1]
    rate = -sum(t * math.log((y - ambient) / (initial - ambient))
                for t, y in train) / sum(t*t for t, _ in train)
    errors = [y - (ambient + (initial - ambient) * math.exp(-rate*t))
              for t, y in points]
    if rate <= 0 or max(map(abs, errors)) > 1e-8:
        raise ValueError('검산 실패')
    return dict(version=1, synthetic=True, sha256=hashlib.sha256(raw).hexdigest(),
                ambient_C=ambient, initial_C=initial, rate_per_s=round(rate, 14),
                validation_s=180, residuals_C=[round(e, 8) + 0.0 for e in errors])


if __name__ == '__main__':
    print(json.dumps(fit(Path(__file__).with_name('observations.csv').read_bytes()), indent=2))
