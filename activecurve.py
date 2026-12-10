from levels import SIZE
from scanline import lookup


class ActiveCurve:
    def __init__(self):
        self.current = None

    @property
    def ink(self):
        return None if self.current is None else self.current[0]

    def switch(self, ink, packed):
        if len(packed) != SIZE:
            raise ValueError('incomplete curve')
        self.current = (ink, bytes(packed))

    def read(self, gray):
        if self.current is None:
            return None
        return lookup(self.current[1], gray)
