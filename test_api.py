from fastapi.testclient import TestClient

from api import app

client = TestClient(app)


def test_checkout_success():
    response = client.post("/checkout", json={"isbn": "1002", "borrower_name": "Anu"})
    assert response.status_code == 200
    assert response.json()["borrower_name"] == "Anu"


def test_checkout_no_copies_returns_409():
    client.post("/checkout", json={"isbn": "1003", "borrower_name": "Anu"})
    response = client.post("/checkout", json={"isbn": "1003", "borrower_name": "Ravi"})
    assert response.status_code == 409
    assert "No copy available" in response.json()["detail"]


def test_unknown_loan_returns_404():
    response = client.get("/loans/999999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"]


def test_search_exact_match_comes_first():
    response = client.get("/books/search", params={"q": "python"})
    assert response.status_code == 200

    titles = [book["title"] for book in response.json()]
    assert len(titles) == 8
    assert titles[0] == "Python"                      # exact match first
    assert titles.index("Python Basics") > 0          # partial matches after it
    assert set(titles[-2:]) == {"Learning Data Science", "Learning SQL"}  # author-only last