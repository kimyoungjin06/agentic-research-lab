"""Reproduce the public teaching data in a separate directory."""
from pathlib import Path
import sys
import numpy as np


def generate(directory):
    directory.mkdir(parents=True, exist_ok=True)
    t = np.linspace(0, 8, 401)
    noise = np.random.default_rng(42).normal(0, 0.04, len(t))
    x = 8 * np.exp(-0.3*t) * np.cos(2*np.pi*1.25*t + 0.1) + 0.4 + noise
    for name, column, scale in [('01', 'time_s', 1), ('02', 'time_ms', 1000), ('05', 'time', 1)]:
        with (directory / (name + '.csv')).open('x', newline='') as out:
            np.savetxt(out, np.c_[t*scale, x], fmt='%.12g', delimiter=',',
                       header=column + ',position_mm', comments='')


if __name__ == '__main__':
    generate(Path(sys.argv[1]))
