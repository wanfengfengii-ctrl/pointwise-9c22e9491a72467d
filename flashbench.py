from plate import Plate
from tooling import image_for


def program(book):
    chips = []
    for number in range(3):
        image = image_for(book, number)
        chip = Plate(image)
        if chip.dump() != image:
            raise IOError('plate readback differs')
        chips.append(chip.dump())
    return tuple(chips)
