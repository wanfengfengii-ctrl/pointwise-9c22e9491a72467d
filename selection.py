def encode(choices):
    if len(choices) != 3 or any(n not in range(3) for n in choices):
        raise ValueError('invalid curve selection')
    a, b, c = choices
    return (a << 4) | (b << 2) | c


def decode(octet):
    choices = ((octet >> 4) & 3, (octet >> 2) & 3, octet & 3)
    if encode(choices) != octet:
        raise ValueError('reserved selection bits')
    return choices
