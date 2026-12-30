"""City: an office building in which the agents of agentctl-core work."""

from __future__ import annotations

from typing import Any


class City:
    id = "city"
    owner = "city"
    requires: tuple[str, ...] = ()
    optional: tuple[str, ...] = ()

    def register(self, api: Any) -> None:
        """Nothing yet."""


contributor = City()
