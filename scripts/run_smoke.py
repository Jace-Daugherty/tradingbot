import pandas as pd
from pathlib import Path

from bot.features.indicators import sma
from bot.strategy.baseline import buy_and_hold


def main():
    # 30 dummy days: 100..129
    idx = pd.date_range("2024-01-01", periods=30, freq="D")
    prices = pd.Series(range(100, 130), index=idx, name="close")

    ma = sma(prices, window=5)
    pos = buy_and_hold(prices)

    print("✅ Dummy prices shape:", prices.shape)
    print("✅ SMA(5) head:\n", ma.head())
    print("✅ Positions head:\n", pos.head())

    Path("state").mkdir(parents=True, exist_ok=True)
    out = pd.concat([prices, ma.rename("sma_5"), pos], axis=1)
    (Path("state") / "smoke_output.csv").write_text(out.to_csv(index=True))
    print("✅ Wrote: state/smoke_output.csv")


if __name__ == "__main__":
    main()
