from curvebook import CurveBook
from lineclock import send
from opening import broadcast
from press import Press
from stock import swatches


def observe(label, press, receipts):
    inks = tuple(h.active.ink for h in press.heads)
    values = tuple(h.active.read(8191) for h in press.heads)
    print(f'{label} receipts={receipts} curves={inks} gray8191={values}')
    return receipts, inks, values


def main():
    press = Press(CurveBook(swatches()))
    first = (1, 1, 1)
    assert press.open_shift(first) == ('OK',) * 3
    choices = (0, 2, 2)
    good = broadcast(press.book, choices)
    cut = send(press.bus, choices, good[:-1], (1, 43, 97))
    rejected = observe('cut', press, cut)
    accepted = observe('next', press, send(press.bus, choices, good, (19, 1)))
    return int(rejected != (('BAD_FRAME',) * 3, first, (456,) * 3) or
               accepted != (('OK',) * 3, choices, (123, 789, 789)))


if __name__ == '__main__':
    raise SystemExit(main())
