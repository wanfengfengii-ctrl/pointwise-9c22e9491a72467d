MAX_BODY = 18432


def check(body, bits):
    if not 0 <= bits <= MAX_BODY * 8 or len(body) != (bits + 7) // 8:
        raise ValueError('invalid payload extent')
    unused = (-bits) % 8
    if unused and body[-1] & ((1 << unused) - 1):
        raise ValueError('nonzero low padding')
