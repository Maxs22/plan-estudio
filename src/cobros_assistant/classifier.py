import logging
import time
from typing import Protocol

import anthropic

from cobros_assistant.config import settings
from cobros_assistant.models import Classification

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """Sos el asistente de soporte de un procesador de pagos en Argentina.
Clasificás consultas de comercios sobre cobros.

Categorías:
- contracargo: el titular de la tarjeta desconoce o disputa una compra.
- liquidacion_demorada: el comercio no recibió la plata de sus ventas en el plazo esperado.
- falla_pos: el terminal o la app de cobro no lee tarjetas, no imprime o no conecta.
- comisiones: dudas o reclamos sobre aranceles, retenciones o descuentos.
- cuenta: alta, baja, datos bancarios, usuarios o accesos.
- otro: cualquier otra cosa.

Urgencia alta si el comercio no puede cobrar ahora o hay plata en riesgo; media si afecta
su operación pero puede esperar; baja si es una consulta informativa.
La respuesta sugerida es breve, en español rioplatense y no promete plazos ni montos."""


class Classifier(Protocol):
    """Interfaz: cualquier objeto con este método sirve. Útil para tests sin llamar a la API."""

    def classify(self, text: str) -> Classification: ...


class ClaudeClassifier:
    def __init__(self, client: anthropic.Anthropic | None = None) -> None:
        # Sin argumentos, el cliente lee ANTHROPIC_API_KEY del entorno.
        self._client = client or anthropic.Anthropic()

    def classify(self, text: str) -> Classification:
        start = time.perf_counter()
        response = self._client.messages.parse(
            model=settings.claude_model,
            max_tokens=settings.max_tokens,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": text}],
            output_format=Classification,
        )
        elapsed_ms = (time.perf_counter() - start) * 1000

        # Costo y latencia por request desde el día uno (semana 6 los pasás a Langfuse).
        logger.info(
            "classify model=%s latency_ms=%.0f input_tokens=%d output_tokens=%d",
            response.model,
            elapsed_ms,
            response.usage.input_tokens,
            response.usage.output_tokens,
        )

        if response.stop_reason == "refusal" or response.parsed_output is None:
            raise ValueError(
                f"El modelo no devolvió una clasificación (stop={response.stop_reason})"
            )
        return response.parsed_output
