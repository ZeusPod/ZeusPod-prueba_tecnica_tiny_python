from datetime import datetime
from .constants import VALID_EVENT_TYPES

def validate_events(events: list[dict]) -> dict:
    """
    Valida una lista de eventos de e-commerce.

    Validaciones aplicadas:
    - event_id requerido
    - user_id requerido
    - event_type debe ser product_view | add_to_cart | purchase
    - timestamp debe ser ISO 8601 válido
    - si event_type == "purchase", price debe ser > 0
    - duplicados detectados por event_id
    """
    seen_ids = {}          # event_id -> primer índice donde apareció
    duplicated_events = []
    invalid_events = []
    valid_events = []

    for i, event in enumerate(events):
        errors = []

        # ── Campos requeridos ──────────────────────────────────────────────
        event_id = event.get("event_id")
        if not event_id:
            errors.append("event_id requerido")

        if not event.get("user_id"):
            errors.append("user_id requerido")

        # ── event_type válido ──────────────────────────────────────────────
        event_type = event.get("event_type")
        if event_type not in VALID_EVENT_TYPES:
            errors.append(f"event_type inválido: '{event_type}'")

        # ── timestamp válido ───────────────────────────────────────────────
        timestamp_str = event.get("timestamp")
        if not timestamp_str:
            errors.append("timestamp requerido")
        else:
            try:
                # Validación simple del formato
                datetime.fromisoformat(timestamp_str.replace("Z", "+00:00"))
            except (ValueError, AttributeError):
                errors.append(f"timestamp inválido: '{timestamp_str}'")

        # ── purchase requiere price > 0 ────────────────────────────────────
        if event_type == "purchase":
            price = event.get("price", 0)
            if not isinstance(price, (int, float)) or price <= 0:
                errors.append(f"purchase requiere price > 0, recibido: {price}")

        # ── Duplicados ─────────────────────────────────────────────────────
        is_duplicate = False
        if event_id:
            if event_id in seen_ids:
                duplicated_events.append({
                    "event_id": event_id,
                    "index": i,
                    "first_seen_at_index": seen_ids[event_id],
                })
                is_duplicate = True
            else:
                seen_ids[event_id] = i

        # ── Clasificación final ────────────────────────────────────────────
        if errors:
            invalid_events.append({"event": event, "errors": errors})
        elif not is_duplicate:
            valid_events.append(event)

    return {
        "total_events": len(events),
        "valid_events": valid_events,
        "invalid_events": invalid_events,
        "duplicated_events": duplicated_events,
        "summary": {
            "total": len(events),
            "valid": len(valid_events),
            "invalid": len(invalid_events),
            "duplicated": len(duplicated_events),
        },
    }
