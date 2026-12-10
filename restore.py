from levels import SIZE


def recover(head_id, image, choices, body, bits):
    ink = choices[head_id]
    inks = sorted(set(choices))
    prefix = SIZE // 3
    tail = SIZE - prefix
    if len(image) != SIZE or bits != len(inks) * tail * 8:
        raise ValueError('incomplete calibration data')
    i = inks.index(ink) * tail
    return image[ink * prefix:(ink + 1) * prefix] + body[i:i + tail]
