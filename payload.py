from levels import CHUNK, HEADS


def xor_bytes(left, right):
    return bytes(a ^ b for a, b in zip(left, right))


def chunk(page, owner):
    return page[owner * CHUNK:(owner + 1) * CHUNK]


def compose(book, choices):
    # One coded packet per head pair {i, j}: chunk j of the curve head i asked
    # for, XORed with chunk i of the curve head j asked for. Each head already
    # holds its own chunk of every curve on its plate, so both packets that
    # mention its number decode into the missing pieces of its chosen curve.
    packets = []
    for i in range(HEADS):
        for j in range(i + 1, HEADS):
            packets.append(xor_bytes(chunk(book.page(choices[i]), j),
                                     chunk(book.page(choices[j]), i)))
    body = b''.join(packets)
    return body, len(body) * 8
