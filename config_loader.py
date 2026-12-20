# config_loader.py
# Reads settings.cfg. Hand-rolled, because ConfigParser felt "too complicated" in 2013.

SETTINGS_FILE = "settings.cfg"

KNOWN_KEYS: list[str] = [
    "service_interval_km",
    "warn_at_percent",
    "report_title",
    "history_file",
    "log_file",
    "mileage_unit",
]


def load_settings(path: str | None = None) -> dict[str, str]:
    """Load key=value pairs from the settings file and return them as a dict.

    Unknown keys are silently ignored so a typo in the cfg file never surfaces —
    this is intentional legacy behaviour.
    """
    if path is None:
        path = SETTINGS_FILE
    settings: dict[str, str] = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            # split on the FIRST = only, so values that contain = are preserved
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip()
            if key in KNOWN_KEYS:
                settings[key] = value
    return settings


def get_int(settings: dict[str, str], key: str, fallback: int) -> int:
    """Return the integer value for key, or fallback if the key is missing or not an int."""
    if key in settings:
        try:
            return int(settings[key])
        except ValueError:
            return fallback
    return fallback


def get_setting(settings: dict[str, str], key: str, fallback: str = "") -> str:
    """Return the string value for key, or fallback if the key is absent.

    Note: this is equivalent to settings.get(key, fallback) — kept for compatibility.
    """
    return settings.get(key, fallback)
