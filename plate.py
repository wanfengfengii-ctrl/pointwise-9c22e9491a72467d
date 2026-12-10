CAPACITY = 12288


class Plate:
    def __init__(self, image):
        if not 0 <= len(image) <= CAPACITY:
            raise ValueError('plate capacity exceeded')
        self.image = bytes(image)

    def dump(self):
        return self.image
