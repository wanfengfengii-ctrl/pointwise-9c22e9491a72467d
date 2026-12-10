from random import Random
from levels import COUNT


def originals(seed=17):
    rng = Random(seed)
    return tuple([rng.randrange(4096) for _ in range(COUNT)] for _ in range(3))


def swatches():
    return tuple([a, b] * (COUNT // 2) for a, b in ((0, 123), (4095, 456), (0, 789)))
