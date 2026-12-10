from levels import pack


class CurveBook:
    def __init__(self, curves):
        if len(curves) != 3:
            raise ValueError('one curve for each ink reference')
        self.pages = tuple(pack(curve) for curve in curves)

    def page(self, curve):
        if curve not in range(3):
            raise KeyError(curve)
        return self.pages[curve]
