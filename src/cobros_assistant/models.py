from enum import StrEnum

from pydantic import BaseModel, Field


class Category(StrEnum):
    CHARGEBACK = "contracargo"
    SETTLEMENT_DELAY = "liquidacion_demorada"
    POS_FAILURE = "falla_pos"
    FEES = "comisiones"
    ACCOUNT = "cuenta"
    OTHER = "otro"


class Urgency(StrEnum):
    LOW = "baja"
    MEDIUM = "media"
    HIGH = "alta"


class Query(BaseModel):
    """Lo que manda el comercio."""

    text: str = Field(min_length=3, max_length=2000)


class Classification(BaseModel):
    """Lo que devuelve el modelo, validado por Pydantic."""

    category: Category
    urgency: Urgency
    suggested_reply: str = Field(description="Respuesta breve en español para el comercio")
