from importlib import import_module


def test_imports():
    import_module("bot")
    import_module("bot.features.indicators")
    import_module("bot.strategy.baseline")
