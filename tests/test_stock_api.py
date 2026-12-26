from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_home_api():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json()["status"] == "running"


def test_stock_analysis():

    response = client.post(
        "/api/v1/stocks/analyze",
        json={
            "symbol": "TCS",
            "analysis_type": "basic"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["symbol"] == "TCS"

    assert data["exchange"] == "NSE"


