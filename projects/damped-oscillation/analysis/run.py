"""Validate the three teaching fixtures and publish the fitted model."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.optimize import curve_fit

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
EXPORT = ROOT.parents[1] / 'exports' / ROOT.name
LIMITS = dict(delta_gamma_per_s=1e-8, gamma_error_per_s=0.005,
              period_error_s=0.002, rmse_mm=0.06)


class MissingUnit(ValueError):
    pass


def read(path):
    with path.open(encoding='utf-8-sig') as file:
        header = file.readline().strip().split(',')
        if len(header) != 2 or header[1] != 'position_mm':
            raise ValueError('위치 열과 단위 확인 필요')
        if header[0] not in ('time_s', 'time_ms'):
            raise MissingUnit('시간 단위 확인 전 보류')
        values = np.loadtxt(file, delimiter=',', comments=None, ndmin=2)
    if values.shape[1] != 2 or len(values) < 10 or not np.isfinite(values).all():
        raise ValueError('데이터 크기 또는 결측값 확인 필요')
    t, x = values.T
    if header[0] == 'time_ms':
        t = t / 1000
    dt = np.diff(t)
    if min(dt) <= 0 or not np.allclose(dt, dt[0]):
        raise ValueError('등간격으로 증가하는 시간 열 필요')
    return t, x


def wave(t, amplitude, gamma, omega, phase, offset):
    return amplitude * np.exp(-gamma*t) * np.cos(omega*t + phase) + offset


def fit(t, x):
    spectrum = abs(np.fft.rfft(x - x.mean()))
    peak = 1 + np.argmax(spectrum[1:])
    omega = 2*np.pi*np.fft.rfftfreq(len(t), t[1]-t[0])[peak]
    initial = [np.ptp(x)/2, 0.1, omega, 0, x.mean()]
    params, _ = curve_fit(wave, t, x, p0=initial,
                          bounds=([0, 0, 0, -np.inf, -np.inf], np.inf))
    return params


def evaluate(directory):
    t, x = read(directory / '01.csv')
    u, y = read(directory / '02.csv')
    if not np.allclose(t, u, atol=1e-12, rtol=0) or not np.array_equal(x, y):
        raise ValueError('두 파일의 관측값 또는 시간이 다름')
    try:
        read(directory / '05.csv')
    except MissingUnit as error:
        hold = str(error)
    else:
        raise ValueError('05.csv 단위 누락 시험 실패')

    p = fit(t, x)
    q = fit(u, y)
    errors = dict(delta_gamma_per_s=abs(p[1]-q[1]), gamma_error_per_s=abs(p[1]-0.3),
                  period_error_s=abs(2*np.pi/p[2]-0.8),
                  rmse_mm=np.mean((x-wave(t, *p))**2)**0.5)
    failed = [key for key, limit in LIMITS.items() if not errors[key] <= limit]
    if failed:
        raise ValueError('검증 실패 ' + ', '.join(failed))
    report = dict(version=1, synthetic=True, samples=len(t),
                  gamma_per_s={'01.csv': p[1], '02.csv': q[1]},
                  held={'05.csv': hold}, metrics=errors, limits=LIMITS,
                  sha256={name: hashlib.sha256((directory/name).read_bytes()).hexdigest()
                          for name in ('01.csv', '02.csv', '05.csv')})
    return t, x, p, report


def plot(t, x, p, path):
    import matplotlib.pyplot as plt
    fig, (top, bottom) = plt.subplots(2, 1, figsize=(10, 5.8), sharex=True,
                                     height_ratios=[2.6, 1], layout='constrained')
    for ax in (top, bottom):
        ax.spines[:].set_visible(False)
        ax.grid(axis='y', color='#dce4e9')
        ax.set_axisbelow(True)
        ax.set_xlim(t.min(), t.max())
    dense = np.linspace(t.min(), t.max(), 2000)
    top.set_title('Damped oscillation   /   Synthetic observations', loc='left',
                  fontsize=16, pad=14, weight='bold', color='#163650')
    top.scatter(t, x, s=10, color='#163650', label='Data', alpha=.65)
    top.plot(dense, wave(dense, *p), color='#008579', lw=2, label='Fit')
    for sign in (1, -1):
        top.plot(dense, p[4]+sign*p[0]*np.exp(-p[1]*dense), '--', color='#cd6328',
                 label='Envelope' if sign == 1 else None)
    top.legend(ncol=3, frameon=False)
    top.set_ylabel('Position (mm)')
    bottom.axhline(0, color='#738a96')
    bottom.scatter(t, x-wave(t, *p), s=8, color='#246391')
    bottom.set_ylabel('Residual (mm)')
    bottom.set_xlabel('Time (s)')
    fig.savefig(path, dpi=160)
    plt.close(fig)


def main():
    t, x, p, report = evaluate(DATA)
    model = dict(version=1, synthetic=True, equation='x = A*exp(-gamma*t)*cos(omega*t+phi)+c',
                 parameters=dict(zip(['A', 'gamma', 'omega', 'phi', 'c'], p)),
                 units=dict(x='mm', t='s', A='mm', gamma='1/s', omega='rad/s', phi='rad', c='mm'),
                 period_s=2*np.pi/p[2], amplitude_half_life_s=np.log(2)/p[1],
                 data_sha256=report['sha256']['01.csv'])
    results = ROOT / 'results'
    results.mkdir(exist_ok=True)
    plot(t, x, p, results / 'fit.png')
    EXPORT.mkdir(exist_ok=True, parents=True)
    for name, content in [('model', model), ('validation', report)]:
        (EXPORT / (name+'.json')).write_text(
            json.dumps(content, ensure_ascii=False, indent=2, allow_nan=False)+'\n', encoding='utf8')
    (EXPORT/'data.csv').write_bytes((DATA/'01.csv').read_bytes())
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
