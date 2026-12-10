import json
import sys
from bus import Bus
from head import Head
from lineclock import send
from levels import COUNT


def inspect(request):
    head = Head(request['number'], bytes.fromhex(request['image']))
    bus = Bus([head])
    for choices, encoded in request['slots']:
        receipt, = send(bus, choices, bytes.fromhex(encoded), (1, 127, 9))
        yield [receipt, head.active.ink, [head.active.read(i) for i in range(COUNT)]]


if __name__ == '__main__':
    for row in inspect(json.load(sys.stdin)):
        print(json.dumps(row, separators=(',', ':')))
