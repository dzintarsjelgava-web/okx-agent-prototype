from fastapi.testclient import TestClient

from app.api import app


client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_strategies():
    response = client.get("/strategies")
    assert response.status_code == 200
    names = {item["name"] for item in response.json()["strategies"]}
    assert names == {"ema_rsi", "sma_cross", "momentum"}


def test_research_validation_rejects_too_few_periods():
    response = client.get("/research", params={"periods": 10})
    assert response.status_code == 422
