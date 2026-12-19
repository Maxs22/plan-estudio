"""Eval mínima de la semana 1: exactitud de categoría y urgencia sobre data/consultas.jsonl.

Uso: uv run python evals/run_evals.py
Cuesta una llamada a la API por consulta. En la semana 5 la pasás a Inspect.
"""

import json
from pathlib import Path

from cobros_assistant.classifier import ClaudeClassifier

DATA = Path(__file__).parent.parent / "data" / "consultas.jsonl"


def main() -> None:
    cases = [json.loads(line) for line in DATA.read_text(encoding="utf-8").splitlines() if line]
    classifier = ClaudeClassifier()
    category_ok = urgency_ok = 0
    for case in cases:
        result = classifier.classify(case["text"])
        cat_hit = result.category == case["category"]
        urg_hit = result.urgency == case["urgency"]
        category_ok += cat_hit
        urgency_ok += urg_hit
        if not (cat_hit and urg_hit):
            print(
                f"FALLA {case['id']}: esperado {case['category']}/{case['urgency']}, "
                f"obtuvo {result.category}/{result.urgency}"
            )
    total = len(cases)
    print(f"\nCategoría: {category_ok}/{total} ({category_ok / total:.0%})")
    print(f"Urgencia:  {urgency_ok}/{total} ({urgency_ok / total:.0%})")


if __name__ == "__main__":
    main()
