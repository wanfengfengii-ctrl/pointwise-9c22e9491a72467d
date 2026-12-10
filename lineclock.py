def send(bus, choices, wire, widths=(64,)):
    if not widths or min(widths) < 1:
        raise ValueError('invalid burst width')
    bus.begin(choices)
    offset = 0
    burst = 0
    while offset < len(wire):
        width = widths[burst % len(widths)]
        bus.feed(wire[offset:offset + width])
        offset += width
        burst += 1
    return bus.end()
