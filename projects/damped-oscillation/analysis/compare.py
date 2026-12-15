"""Compare displacement forecasts on a time interval held out from fitting."""
import argparse
import hashlib
from pathlib import Path

import numpy as np
from scipy.optimize import curve_fit
from run import DATA, fit, read, wave


def training_rows(t, train_seconds):
    if not np.isfinite(train_seconds) or train_seconds <= 0:
        raise ValueError('학습 구간 길이는 양의 유한한 초여야 합니다')
    # Keep a sample on the cutoff despite origin subtraction or ms-to-s rounding.
    clock_precision = np.spacing(max(abs(t[0]), abs(t[-1]), train_seconds))
    tolerance = min(2 * clock_precision, (t[1] - t[0]) / 4)
    return t - t[0] <= train_seconds + tolerance


def compare(t, x, train_seconds=5.0):
    train = training_rows(t, train_seconds)
    if train.sum() < 10 or train.all():
        raise ValueError('학습 구간에 10점 이상, 이후 검증 구간에 1점 이상 필요')
    t = t - t[0]
    p = fit(t[train], x[train])

    def reciprocal(t, a, k, w, phase, c):
        return c + a * np.cos(w*t + phase) / (1+k*t)

    def constant(t, a, w, phase, c):
        return wave(t, a, 0, w, phase, c)

    for name, fn, initial in [('일정', constant, np.delete(p, 1)),
                              ('역수', reciprocal, p), ('지수', wave, p)]:
        lower = [0]*(len(initial)-2) + [-np.inf, -np.inf]
        coeff, _ = curve_fit(fn, t[train], x[train], p0=initial, bounds=(lower, np.inf))
        errors = x - fn(t, *coeff)
        rmse = [np.sqrt(np.mean(errors[mask]**2)) for mask in (train, ~train)]
        yield name, coeff, rmse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv', type=Path, nargs='?', default=DATA / '06.csv',
                        help='time_s 또는 time_ms와 position_mm 두 열이 있는 CSV')
    parser.add_argument('--train-seconds', type=float, default=5,
                        help='첫 관측 시각부터 계산한 학습 구간 길이(초), 기본값 5')
    args = parser.parse_args()
    try:
        t, x = read(args.csv)
        results = list(compare(t, x, args.train_seconds))
    except (OSError, ValueError, RuntimeError) as error:
        raise SystemExit(f'분석 보류: {error}') from None
    count = int(np.count_nonzero(training_rows(t, args.train_seconds)))
    print(hashlib.sha256(args.csv.read_bytes()).hexdigest())
    print(f'학습 {count}점, 검증 {len(t) - count}점')
    for name, coeff, (train, test) in results:
        print(name, '학습 %.5f mm, 예측 %.5f mm' % (train, test), coeff)


if __name__ == '__main__':
    main()
