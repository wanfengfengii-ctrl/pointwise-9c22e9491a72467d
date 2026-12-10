import struct
import selection

LAYOUT = struct.Struct('>2sBI')


def make(choices, bits):
    return LAYOUT.pack(b'IC', selection.encode(choices), bits)


def parse(header):
    if len(header) != LAYOUT.size:
        raise ValueError('short header')
    magic, code, bits = LAYOUT.unpack(header)
    if magic != b'IC':
        raise ValueError('wrong slot family')
    return selection.decode(code), bits
