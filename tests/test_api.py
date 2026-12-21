from fastapi.testclient import TestClient

from cobros_assistant.main import app, get_classifier
from cobros_assistant.models import Category, Classification, Urgency


class FakeClassifier:
    """Doble de prueba: no llama a la API, así los tests son rápidos y gratis."""

    def classify(self, text: str) -> Classification:
        return Classification(
            category=Category.POS_FAILURE,
            urgency=Urgency.HIGH,
            suggested_reply="Probá reiniciar el equipo.",
        )


app.dependency_overrides[get_classifier] = FakeClassifier
client = TestClient(app)


def test_health() -> None:
    assert client.get("/health").json() == {"status": "ok"}


def test_classify_returns_valid_json() -> None:
    response = client.post("/classify", json={"text": "El posnet no lee ninguna tarjeta"})
    assert response.status_code == 200
    body = response.json()
    assert body["category"] == "falla_pos"
    assert body["urgency"] == "alta"


def test_classify_rejects_empty_text() -> None:
    response = client.post("/classify", json={"text": ""})
    assert response.status_code == 422


def test_classify_rejects_text_over_2000_chars() -> None:
    response = client.post("/classify", json={"text": "a" * 2001})
    assert response.status_code == 422


def test_classify_accepts_text_of_exactly_2000_chars() -> None:
    response = client.post("/classify", json={"text": "a" * 2000})
    assert response.status_code == 200
