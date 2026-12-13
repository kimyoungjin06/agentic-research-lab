"""A finite candidate comparison for teaching, not symbolic regression."""
import numpy as np
from scipy.optimize import curve_fit
from run import fit, read, wave


def compare(t, x):
    train = t <= 5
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


if __name__ == '__main__':
    from pathlib import Path
    from tempfile import TemporaryDirectory

    # Recreate the workshop's sixth fixture without modifying the original data.
    rng = np.random.default_rng(42)
    t = np.linspace(0, 8, 401)
    rng.normal(0, 0.04, len(t))  # first fixture
    x = 8*np.exp(-0.55*t)*np.cos(2*np.pi*1.25*t+.1)+.4+rng.normal(0,.04,len(t))
    with TemporaryDirectory() as tmp:
        path = Path(tmp)/'06.csv'
        np.savetxt(path, np.c_[t,x], fmt='%.12g', delimiter=',',
                   header='time_s,position_mm', comments='')
        import hashlib
        print(hashlib.sha256(path.read_bytes()).hexdigest())
        for name, coeff, (train, test) in compare(*read(path)):
            print(name, '학습 %.5f mm, 예측 %.5f mm' % (train, test), coeff)
