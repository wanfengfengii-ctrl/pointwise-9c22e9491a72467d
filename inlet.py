from bitbody import MAX_BODY
from slotheader import LAYOUT


class Inlet:
    def __init__(self):
        self.buffer = bytearray()
        self.overflow = False

    def feed(self, data):
        if self.overflow:
            return
        if len(self.buffer) + len(data) > LAYOUT.size + MAX_BODY + 4:
            self.overflow = True
        else:
            self.buffer.extend(data)

    def take(self):
        if self.overflow:
            raise ValueError('overfull slot')
        return bytes(self.buffer)
