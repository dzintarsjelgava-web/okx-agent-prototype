from app.paper_trading import PaperOrderManager
from app.strategy import EmaCrossoverStrategy


def test_ema_strategy_rejects_invalid_windows():
    try:
        EmaCrossoverStrategy(short_window=21, long_window=9)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid windows should raise ValueError")


def test_ema_strategy_returns_hold_for_empty_prices():
    strategy = EmaCrossoverStrategy()
    assert strategy.generate([]) == []


def test_paper_order_buy_and_sell_updates_position():
    manager = PaperOrderManager(initial_cash=10_000, max_position_pct=0.25)

    bought = manager.buy(price=100, timestamp="2026-01-01")
    assert bought["position"] > 0

    sold = manager.sell(price=120, timestamp="2026-01-02")
    assert sold["position"] == 0
    assert sold["cash"] > 10_000


def test_paper_order_rejects_invalid_buy_price():
    manager = PaperOrderManager(initial_cash=10_000)

    try:
        manager.buy(price=0, timestamp="2026-01-01")
    except ValueError:
        pass
    else:
        raise AssertionError("A zero price should raise ValueError")
