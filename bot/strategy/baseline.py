import pandas as pd


def buy_and_hold(prices: pd.Series) -> pd.Series:
    """
    Baseline strategy: always long (1.0) with same index as prices.
    """
    return pd.Series(1.0, index=prices.index, name="position")
