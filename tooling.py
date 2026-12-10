from levels import CHUNK


def image_for(book, head_id):
    # Head k keeps chunk k of every curve. Choices are unknown at programming
    # time, so the three plates must differ by head, not by ink.
    return b''.join(book.page(ink)[head_id * CHUNK:(head_id + 1) * CHUNK]
                    for ink in range(3))
