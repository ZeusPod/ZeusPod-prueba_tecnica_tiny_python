from datetime import datetime, timezone
from typing import Optional

def parse_dt(value: Optional[str]) -> Optional[datetime]:
    """
    Convierte string ISO 8601 a datetime aware (UTC). 
    Retorna None si falla o si el valor es vacío.
    """
    if not value:
        return None
    try:
        # Reemplazamos Z por +00:00 para compatibilidad con fromisoformat en Python < 3.11
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except (ValueError, AttributeError):
        return None
