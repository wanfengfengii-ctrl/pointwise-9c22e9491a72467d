import itertools
import json
import subprocess
import sys
import unittest
from curvebook import CurveBook
from flashbench import program
from levels import COUNT
from opening import broadcast
from stock import originals


class IsolatedReadback(unittest.TestCase):
    def test_selection_after_programming(self):
        patterns = ([0] * COUNT, [4095] * COUNT, [0, 4095] * (COUNT // 2))
        for curves in (originals(17), patterns):
            book = CurveBook(curves)
            images = program(book)
            self.assertEqual(len(images), 3)
            slots = []
            for choices in itertools.product(range(3), repeat=3):
                wire = broadcast(book, choices)
                self.assertLessEqual(len(wire) - 11, 18432)
                slots.append((choices, wire.hex()))
            for number, image in enumerate(images):
                self.assertLessEqual(len(image), 12288)
                request = {'number': number, 'image': image.hex(), 'slots': slots}
                child = subprocess.run([sys.executable, '-B', 'readback.py'], input=json.dumps(request),
                                       text=True, capture_output=True, check=True)
                rows = child.stdout.splitlines()
                self.assertEqual(len(rows), len(slots))
                for (choices, _), row in zip(slots, rows):
                    ink = choices[number]
                    self.assertEqual(json.loads(row), ['OK', ink, list(curves[ink])])
