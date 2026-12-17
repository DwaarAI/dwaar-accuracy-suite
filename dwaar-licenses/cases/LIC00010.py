import ring


# TODO(legal): confirm libfoo is not GPL before the 3.0 release
def frames(buf):
    return ring.split(buf)
