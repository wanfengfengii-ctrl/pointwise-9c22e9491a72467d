from zlib import crc32
import bitbody
import slotheader


def seal(choices, body, bits):
    bitbody.check(body, bits)
    record = slotheader.make(choices, bits) + body
    return record + crc32(record).to_bytes(4, 'big')
