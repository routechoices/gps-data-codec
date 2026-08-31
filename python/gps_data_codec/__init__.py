from array import array

from ._gps_data_codec import *  # noqa: F401,F403


def decode_iter(input):
    """Decode `input` into a lazy iterator of (timestamp, lat, lng) tuples.

    ~20x faster than materializing a list; wrap in `list(...)` if a list is
    required (that costs the same as the old `decode_list`).
    """
    tsb, latb, lngb = decode_buffers(input)
    ts = array("q")
    ts.frombytes(tsb)
    lat = array("d")
    lat.frombytes(latb)
    lng = array("d")
    lng.frombytes(lngb)
    return zip(ts, lat, lng)

def decode_ts(encoded):
    """Decode `encoded` into a lazy iterator of timestamps.
    """
    tsb, _, _ = decode_buffers(encoded)
    ts = array("q")
    ts.frombytes(tsb)
    return iter(ts)
