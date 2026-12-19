import logging
from functools import lru_cache
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException

from cobros_assistant.classifier import Classifier, ClaudeClassifier
from cobros_assistant.models import Classification, Query

logging.basicConfig(level=logging.INFO)

app = FastAPI(title="cobros-assistant")


@lru_cache
def get_classifier() -> Classifier:
    """Dependencia de FastAPI: en los tests se reemplaza por un fake."""
    return ClaudeClassifier()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/classify")
def classify(
    query: Query,
    classifier: Annotated[Classifier, Depends(get_classifier)],
) -> Classification:
    try:
        return classifier.classify(query.text)
    except ValueError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
