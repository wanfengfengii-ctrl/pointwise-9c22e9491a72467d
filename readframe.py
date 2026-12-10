from zlib import crc32
import bitbody
import slotheader


def open_frame(record, wanted):
    cut = slotheader.LAYOUT.size
    if len(record) < cut + 4:
        raise ValueError('short slot')
    choices, bits = slotheader.parse(record[:cut])
    if choices != tuple(wanted):
        raise ValueError('selection differs from console')
    body = bytes(record[cut:-4])
    bitbody.check(body, bits)
    if crc32(record[:-4]) != int.from_bytes(record[-4:], 'big'):
        raise ValueError('slot checksum')
    return body, bits
