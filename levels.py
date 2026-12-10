COUNT = 8192
SIZE = COUNT * 3 // 2
# Three heads, one chunk per curve on each head (coded caching, t=1).
HEADS = 3
CHUNK = SIZE // HEADS


def pack(values):
    if len(values) != COUNT:
        raise ValueError('curve length')
    raw = bytearray()
    for i in range(0, COUNT, 2):
        a, b = values[i:i + 2]
        if not (0 <= a < 4096 and 0 <= b < 4096):
            raise ValueError('calibration outside 12 bits')
        raw.extend((a >> 4, ((a & 15) << 4) | (b >> 8), b & 255))
    return bytes(raw)
