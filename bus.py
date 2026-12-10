class Bus:
    def __init__(self, heads):
        self.heads = tuple(heads)

    def begin(self, choices):
        for head in self.heads:
            head.begin(choices)

    def feed(self, data):
        for head in self.heads:
            head.feed(data)

    def end(self):
        return tuple(head.end() for head in self.heads)
