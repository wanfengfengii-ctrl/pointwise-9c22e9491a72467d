from activecurve import ActiveCurve
from inlet import Inlet
from plate import Plate
from readframe import open_frame
from restore import recover
from selection import encode


class Head:
    def __init__(self, number, image):
        if number not in range(3):
            raise ValueError('unknown head')
        self.number = number
        self.plate = Plate(image)
        self.active = ActiveCurve()
        self.slot = None

    def begin(self, choices):
        if self.slot is not None:
            raise RuntimeError('slot in progress')
        encode(choices)
        self.choices = tuple(choices)
        self.slot = Inlet()

    def feed(self, data):
        self.slot.feed(data)

    def end(self):
        slot, self.slot = self.slot, None
        try:
            body, bits = open_frame(slot.take(), self.choices)
            packed = recover(self.number, self.plate.dump(), self.choices, body, bits)
            self.active.switch(self.choices[self.number], packed)
        except ValueError:
            return 'BAD_FRAME'
        return 'OK'
