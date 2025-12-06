import os

def get_env(key: str, default: str | None = None, required: bool = False) -> str | None:
    val = os.getenv(key, default)
    if required and val is None:
        raise RuntimeError(f"Missing required env var: {key}")
    return val
