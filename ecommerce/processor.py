from typing import Optional
from .validation import validate_events
from .metrics import calculate_metrics
from .utils import parse_dt

def get_metrics(
    events: list[dict],
    country: Optional[str] = None,
    from_date: Optional[str] = None,
    to_date: Optional[str] = None,
) -> dict:
    """
    Punto de entrada principal del procesamiento.
    """
    # ── Paso 1: Validar ────────────────────────────────────────────────────
    validation_result = validate_events(events)
    valid_events = validation_result["valid_events"]

    # ── Paso 2: Filtrar ────────────────────────────────────────────────────
    filtered = apply_filters(valid_events, country, from_date, to_date)

    # ── Paso 3: Calcular métricas ──────────────────────────────────────────
    metrics = calculate_metrics(filtered)

    # ── Paso 4: Respuesta ──────────────────────────────────────────────────
    return {
        "filters_applied": {
            "country": country,
            "from_date": from_date,
            "to_date": to_date,
        },
        "validation_summary": validation_result["summary"],
        "metrics": metrics,
    }

def apply_filters(
    events: list[dict],
    country: Optional[str],
    from_date: Optional[str],
    to_date: Optional[str],
) -> list[dict]:
   
   
    """Filtra eventos válidos por país y/o rango de fechas."""

    dt_from = parse_dt(from_date)
    dt_to = parse_dt(to_date)

    result = []
    for event in events:
        # Filtro por país
        if country and event.get("country", "").upper() != country.upper():
            continue

        # Filtro por rango de fechas
        if dt_from or dt_to:
            event_dt = parse_dt(event.get("timestamp"))
            if event_dt is None:
                continue
            if dt_from and event_dt < dt_from:
                continue
            if dt_to and event_dt > dt_to:
                continue

        result.append(event)

    return result
