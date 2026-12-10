from bitbody import MAX_BODY
from frame import seal
from payload import compose
from selection import encode


class SlotFull(ValueError):
    def __init__(self, size):
        self.required = size
        super().__init__(f'CURVE_SLOT_FULL required={size} limit={MAX_BODY}')


def broadcast(book, choices):
    encode(choices)
    body, bits = compose(book, choices)
    if len(body) > MAX_BODY:
        raise SlotFull(len(body))
    return seal(choices, body, bits)
