# Python para alguien que viene de TypeScript

Guía corta de sintaxis y buenas prácticas, con ejemplos de este mismo repo. No reemplaza al [tutorial oficial](https://docs.python.org/3/tutorial/index.html): te dice qué mirar primero y qué cambia respecto de TS.

## 1. Tooling: el equivalente a tu stack de JS

| En JS/TS | En Python (este repo) | Para qué |
| --- | --- | --- |
| npm / pnpm + package.json | `uv` + `pyproject.toml` | Dependencias, entorno y scripts |
| node_modules | `.venv/` | Entorno aislado por proyecto (nunca instales global) |
| package-lock.json | `uv.lock` | Versiones exactas, se commitea |
| ESLint + Prettier | `ruff check` + `ruff format` | Lint y formato, una sola herramienta |
| tsc --noEmit | `mypy` (modo strict) | Chequeo de tipos |
| Jest / Vitest | `pytest` | Tests |
| Zod | Pydantic | Validación de datos en runtime con tipos |
| Express / Fastify | FastAPI | API HTTP |
| dotenv | pydantic-settings | Config desde variables de entorno |

Comandos del día a día:

```bash
uv sync                      # instala todo (como npm install)
uv add httpx                 # agrega una dependencia
uv add --dev pytest          # dependencia de desarrollo
uv run pytest                # corre un comando dentro del entorno
uv run ruff check . --fix    # lint con autofix
uv run ruff format .         # formato
uv run mypy src              # tipos
uv run uvicorn cobros_assistant.main:app --reload   # levanta la API
```

## 2. Sintaxis: lo que más cambia

```python
# Variables: sin let/const. Constantes en MAYÚSCULAS por convención.
MAX_INTENTOS = 3
nombre = "Maxs"

# Strings: f-strings en vez de template literals
saludo = f"Hola {nombre}, tenés {MAX_INTENTOS} intentos"

# Bloques por indentación (4 espacios), sin llaves ni punto y coma
if MAX_INTENTOS > 2:
    print("muchos")
elif MAX_INTENTOS == 2:
    print("dos")
else:
    print("pocos")

# null/undefined -> None. Comparalo con "is", no con ==
valor = None
if valor is None:
    ...

# true/false -> True/False. && || ! -> and or not
if True and not False:
    ...

# Arrays -> list, objetos -> dict, también tuple y set
ventas = [100, 250, 80]
comercio = {"id": 1, "nombre": "Kiosco"}

# map/filter -> comprehensions (la forma idiomática)
grandes = [v for v in ventas if v > 90]  # filter
con_iva = [v * 1.21 for v in ventas]  # map
por_id = {c["id"]: c for c in [comercio]}  # objeto a partir de lista

# Desestructuración
primero, *resto = ventas
for i, venta in enumerate(ventas):  # en vez de forEach((v, i) => ...)
    ...
for clave, valor in comercio.items():  # en vez de Object.entries
    ...


# Funciones: tipos con anotaciones, valores por defecto, argumentos por nombre
def cobrar(monto: float, cuotas: int = 1, *, moneda: str = "ARS") -> str:
    return f"{monto} {moneda} en {cuotas} cuotas"


cobrar(1000, 3, moneda="USD")  # lo que va después de * es solo por nombre

# Lambdas: solo una expresión. Si necesitás más, def.
ordenadas = sorted(ventas, key=lambda v: -v)
```

## 3. Tipos

```python
# Unión y opcional: str | None (como string | null)
def buscar(id: int) -> dict[str, str] | None: ...


# Genéricos con [] en vez de <>
ids: list[int] = []
cache: dict[str, float] = {}

# Enums de strings: StrEnum (ver src/cobros_assistant/models.py)
from enum import StrEnum


class Urgency(StrEnum):
    HIGH = "alta"


# Interfaces estructurales: Protocol (ver Classifier en classifier.py).
# Igual que una interface de TS: cualquier clase con ese método la cumple.
```

Los tipos no se chequean en runtime salvo en modelos Pydantic. Por eso corremos `mypy --strict` en CI, igual que `tsc --noEmit`.

## 4. Clases y datos

```python
from dataclasses import dataclass
from pydantic import BaseModel


# Datos internos simples: dataclass
@dataclass(frozen=True)  # frozen = inmutable
class Venta:
    monto: float
    cuotas: int = 1


# Datos que entran o salen del sistema (API, LLM, archivos): Pydantic
class Query(BaseModel):
    text: str


Query.model_validate({"text": "hola"})  # valida como zod.parse
Query(text="hola").model_dump()  # a dict / JSON
```

Regla práctica: Pydantic en los bordes, dataclasses adentro.

## 5. Errores

```python
try:
    resultado = clasificar(texto)
except ValueError as exc:  # capturá excepciones concretas, nunca un except vacío
    logger.warning("falló: %s", exc)
    raise HTTPException(502) from exc  # "from" conserva la causa original
finally:
    ...
```

## 6. async

FastAPI acepta funciones `def` y `async def`. Usá `async def` solo si todo lo que llamás adentro es async (por ejemplo `anthropic.AsyncAnthropic`). Una llamada bloqueante dentro de `async def` frena todo el servidor, a diferencia de Node, donde casi todo es async por defecto. Este repo arranca con `def` a propósito; pasarlo a async es un buen ejercicio de la semana 2.

```python
import asyncio


async def clasificar_varias(textos: list[str]) -> list[str]:
    return await asyncio.gather(*(clasificar(t) for t in textos))  # como Promise.all
```

## 7. Buenas prácticas que más se notan en una revisión de código

- **Nombres PEP 8:** `snake_case` para variables, funciones y módulos; `PascalCase` para clases; `MAYÚSCULAS` para constantes. Ruff (regla N) te lo marca.
- **Nunca un default mutable:** `def f(items: list[str] = [])` comparte la misma lista entre llamadas. Usá `None` y creala adentro.
- **Context managers para recursos:** `with open(path) as f:` cierra el archivo solo. Mejor aún, `Path(path).read_text()`.
- **`pathlib` en vez de concatenar rutas** (ver `evals/run_evals.py`).
- **`logging` en vez de `print`** en código de la app; `print` queda para scripts.
- **Imports absolutos** desde el paquete (`from cobros_assistant.models import ...`), ordenados por ruff.
- **Funciones chicas y puras** donde se pueda; la API y el LLM, en los bordes, detrás de una interfaz (`Classifier`) para poder testear con un fake.
- **Docstrings** en funciones públicas con triple comilla, diciendo qué hace y no cómo.
- **Secretos solo en `.env`**, que está en `.gitignore`. Nunca en el código.
- **Tests sin red:** los tests de `tests/` usan un fake y no gastan API. Las evals de `evals/` sí llaman al modelo y se corren aparte.

## 8. Estructura del proyecto

```
src/cobros_assistant/   código de la app (layout "src", evita imports accidentales)
tests/                  tests rápidos, sin API
evals/                  evaluaciones que llaman al modelo
data/                   casos de prueba (inventados, nunca datos reales de clientes)
docs/                   esta guía y las checklists semanales
```

## 9. Qué leer del tutorial oficial

De [The Python Tutorial](https://docs.python.org/3/tutorial/index.html), en este orden: 3 (introducción informal), 4 (control de flujo y funciones), 5 (estructuras de datos), 6 (módulos), 8 (errores) y 9 (clases). Lo demás, cuando lo necesites.
