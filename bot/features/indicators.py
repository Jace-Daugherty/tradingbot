import pandas as pd


def sma(series: pd.Series, window: int = 14) -> pd.Series:
    """
    Simple Moving Average.
    Uses min_periods=window so the first (window-1) values are NaN.
    """
    return series.rolling(window=window, min_periods=window).mean()
