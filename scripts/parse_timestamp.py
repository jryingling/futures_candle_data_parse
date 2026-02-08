# put this in some json outside the code, figure out how

UNIX_EPOCHS = [
    ("s", 1e9, 1e10),
    ("ms", 1e12, 1e13),
]

import pandas as pd
from datetime import datetime

def parse_timestamp(col: pd.Series) -> pd.Series:

    if col.ndim > 1:
        raise TypeError("Timestamp Column must be 1-Dimensional")
    else:
        print("DEBUG: 1-dimensional")

    if pd.api.types.is_numeric_dtype(col):
        x = pd.to_numeric(col, errors="coerce")
        if x.isna().any():
            # will this ever get hit?
            raise TypeError("Timestamp Column containe Non-Numeric Data")

        median = x.median()

        x_unit = None
        for unit, low, high in UNIX_EPOCHS:
            if low <= median < high:
                x_unit = unit
                break

        if x_unit is None:
            raise TypeError("Timestamp column UET scale unrecognized")

        ts = pd.to_datetime(x, unit=x_unit, utc=True)

        print("DEBUG: passed unix epoch time checks")
        
    else:
        ts = pd.to_datetime(col, utc=True, errors="coerce")
        if ts.isna().any():
            raise TypeError("Timestamp datetime strings invalid")

        print("DEBUG: successfuly converted non-numeric to UTC")

    return ts