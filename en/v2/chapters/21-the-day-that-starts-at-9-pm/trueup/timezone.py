"""Source timestamps in the loggers' timezone."""
import pandas as pd

TZ = "America/Sao_Paulo"


def pojoaque_local(start):
    """The instant of each manufacturer-B reading, on the loggers.

    Through 2/11/2027 the API sent logger time, with no zone;
    since 2/12/2027 (API v2), it sends UTC, with 'Z' at the end.
    """
    utc = start.str.endswith("Z")
    in_utc = pd.to_datetime(start[utc], utc=True)
    from_utc = in_utc.dt.tz_convert(TZ)
    local = pd.to_datetime(start[~utc]).dt.tz_localize(TZ)
    return pd.concat([from_utc, local]).sort_index()
