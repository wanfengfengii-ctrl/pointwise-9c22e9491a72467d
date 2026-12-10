from curvebook import CurveBook
from opening import SlotFull
from press import Press
from stock import originals


def main():
    curves = originals()
    press = Press(CurveBook(curves))
    choices = (0, 1, 2)
    try:
        receipts = press.open_shift(choices)
    except SlotFull as exc:
        print(exc, 'active=' + str(tuple(h.active.ink for h in press.heads)))
        return 1
    matches = tuple(h.active.ink == ink and all(h.active.read(i) == v for i, v in enumerate(curves[ink]))
                    for h, ink in zip(press.heads, choices))
    print(f'receipts={receipts} all_values_match={matches}')
    return int(receipts != ('OK',) * 3 or not all(matches))


if __name__ == '__main__':
    raise SystemExit(main())
