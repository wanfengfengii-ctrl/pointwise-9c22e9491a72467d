from levels import SIZE


def image_for(book, head_id):
    width = SIZE // 3
    return b''.join(book.page(ink)[:width] for ink in range(3))
