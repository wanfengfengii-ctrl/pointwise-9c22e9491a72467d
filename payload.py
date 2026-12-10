from levels import SIZE


def compose(book, choices):
    inks = sorted(set(choices))
    tails = [book.page(ink)[SIZE // 3:] for ink in inks]
    body = b''.join(tails)
    return body, len(body) * 8
