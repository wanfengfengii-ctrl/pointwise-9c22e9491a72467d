from levels import CHUNK, HEADS, SIZE


def pair_index(i, j):
    # Slots in body follow (0,1), (0,2), (1,2), ...
    return i * (2 * HEADS - i - 1) // 2 + (j - i - 1)


def recover(head_id, image, choices, body, bits):
    ink = choices[head_id]
    packet_count = HEADS * (HEADS - 1) // 2
    if (len(image) != HEADS * CHUNK or
            bits != packet_count * CHUNK * 8 or
            len(body) != packet_count * CHUNK):
        raise ValueError('incomplete calibration data')

    def plate_chunk(curve):
        # Plate of head k stores chunk k of each curve, indexed by curve number.
        return image[curve * CHUNK:(curve + 1) * CHUNK]

    pieces = [None] * HEADS
    # W(ink, head_id) lives on this head's own plate.
    pieces[head_id] = plate_chunk(ink)
    for other in range(HEADS):
        if other == head_id:
            continue
        i, j = (other, head_id) if other < head_id else (head_id, other)
        packet = body[pair_index(i, j) * CHUNK:(pair_index(i, j) + 1) * CHUNK]
        # The pair packet's local term is chunk head_id of the curve that
        # `other` asked for; XOR it out to obtain this head's missing chunk.
        known = plate_chunk(choices[other])
        pieces[other] = bytes(a ^ b for a, b in zip(packet, known))

    packed = b''.join(pieces)
    if len(packed) != SIZE:
        raise ValueError('incomplete curve')
    return packed
