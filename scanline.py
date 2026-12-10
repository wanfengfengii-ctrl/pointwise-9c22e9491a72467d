from levels import COUNT


def lookup(packed, gray):
    if not 0 <= gray < COUNT:
        raise IndexError(gray)
    pos = (gray // 2) * 3
    if gray % 2:
        return ((packed[pos + 1] & 15) << 8) | packed[pos + 2]
    return (packed[pos] << 4) | (packed[pos + 1] >> 4)
