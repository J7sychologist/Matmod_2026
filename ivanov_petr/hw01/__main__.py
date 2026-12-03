import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def f(N, r, K):
    return r * N * (1 - N / K)


def solve():
    a = 0.1
    b = 1000
    n = 10
    t = 0
    h = 0.5
    res = []
    while t <= 100:
        res.append((t, n))
        n = n + h * f(n, a, b)
        t = t + h
    return res


def exact(t, a, b, n0):
    return b / (1 + (b / n0 - 1) * np.exp(-a * t))


def main():
    data = solve()
    ts = [x[0] for x in data]
    ns = [x[1] for x in data]
    ex = [exact(t, 0.1, 1000, 10) for t in ts]
    plt.plot(ts, ns, label='euler')
    plt.plot(ts, ex, label='exact')
    plt.legend()
    plt.savefig('plot.png')
    print('max diff between euler and exact solution:', max(abs(x - y) for x, y in zip(ns, ex)))


if __name__ == '__main__':
    main()
