import unittest
from zlib import crc32
from curvebook import CurveBook
from levels import COUNT
from lineclock import send
from opening import broadcast
from press import Press
from stock import originals


def signed(raw):
    return raw + crc32(raw).to_bytes(4, 'big')


class ShiftRegression(unittest.TestCase):
    def setUp(self):
        self.curves = originals(72)
        self.press = Press(CurveBook(self.curves))
        self.start = (1, 1, 1)
        self.next = (0, 2, 2)
        self.assertEqual(self.press.open_shift(self.start), ('OK',) * 3)
        self.good = broadcast(self.press.book, self.next)

    def check_active(self, choices):
        for head, ink in zip(self.press.heads, choices):
            self.assertEqual(head.active.ink, ink)
            self.assertEqual([head.active.read(i) for i in range(COUNT)], self.curves[ink])

    def test_last_byte_before_end(self):
        bus = self.press.bus
        bus.begin(self.next)
        for value in self.good:
            bus.feed(bytes([value]))
        self.check_active(self.start)
        self.assertEqual(bus.end(), ('OK',) * 3)
        self.check_active(self.next)

    def test_bad_then_good(self):
        raw = self.good[:-4]
        nbits = int.from_bytes(raw[3:7], 'big')
        padbits = ((nbits + 7) // 8) * 8 - 1
        malformed = {
            'magic': signed(b'XX' + raw[2:]),
            'large': signed(raw[:3] + (18432 * 8 + 1).to_bytes(4, 'big') + raw[7:]),
            'padding': signed(raw[:3] + padbits.to_bytes(4, 'big') + raw[7:-1] + bytes([raw[-1] | 1])),
            'checksum': raw + bytes([self.good[-4] ^ 1]) + self.good[-3:],
            'empty': b'', 'truncated': self.good[:-1], 'extra': self.good + b'\x00',
            'selection': signed(raw[:2] + b'\x00' + raw[3:]),
            'reserved': signed(raw[:2] + b'\xff' + raw[3:]),
        }
        for case, packet in malformed.items():
            with self.subTest(case=case):
                self.assertEqual(send(self.press.bus, self.next, packet, (1, 69)), ('BAD_FRAME',) * 3)
                self.check_active(self.start)
                self.assertEqual(send(self.press.bus, self.next, self.good), ('OK',) * 3)
                self.check_active(self.next)
                self.assertEqual(self.press.open_shift(self.start), ('OK',) * 3)
