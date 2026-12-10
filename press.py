from bus import Bus
from flashbench import program
from head import Head
from lineclock import send
from opening import broadcast


class Press:
    def __init__(self, book):
        self.book = book
        self.images = program(book)
        self.heads = tuple(Head(n, image) for n, image in enumerate(self.images))
        self.bus = Bus(self.heads)

    def open_shift(self, choices):
        wire = broadcast(self.book, choices)
        return send(self.bus, choices, wire)
