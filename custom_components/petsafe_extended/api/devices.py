"""PetSafe device helpers built on top of petsafe-api."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any


def get_device_name(device: Any) -> str:
    """Return a device's display name, or its API name when it has none.

    petsafe-api reads the name straight from the API response, so friendly_name
    raises KeyError for a feeder or litterbox that was never given one.
    """
    try:
        name = device.friendly_name
    except AttributeError, KeyError, TypeError:
        name = None
    if name:
        return name
    data = getattr(device, "data", None)
    raw_name = data.get("friendlyName") if isinstance(data, Mapping) else None
    return raw_name if isinstance(raw_name, str) and raw_name else device.api_name
