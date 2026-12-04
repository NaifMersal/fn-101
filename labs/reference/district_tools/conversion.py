from .arithmetic.units import to_cubic_metres


def format_reading(litres: float) -> str:
    """Format a reading with its converted unit."""
    if litres < 0:
        raise ValueError("litres must be nonnegative")
    return f"{to_cubic_metres(litres):.3f} m³"
