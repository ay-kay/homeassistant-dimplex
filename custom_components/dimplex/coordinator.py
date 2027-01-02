"""DataUpdateCoordinator for Dimplex integration."""
from __future__ import annotations

import logging
from collections.abc import Callable
from datetime import timedelta
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import ConfigEntryAuthFailed
from homeassistant.helpers.entity import Entity
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import (
    DataUpdateCoordinator,
    UpdateFailed,
)

from .api import DimplexApiClient, DimplexApiError, DimplexAuthError
from .const import DOMAIN, DEFAULT_SCAN_INTERVAL, MAX_MISSED_POLLS

_LOGGER = logging.getLogger(__name__)


class DimplexCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Coordinator for Dimplex data updates."""

    config_entry: ConfigEntry

    def __init__(
        self,
        hass: HomeAssistant,
        client: DimplexApiClient,
        entry: ConfigEntry,
    ) -> None:
        """Initialize the coordinator."""
        self.client = client
        self.config_entry = entry
        # Polls in a row without a value, per variable
        self._missed_polls: dict[str, int] = {}
        # Last counter value whose two words came from the same answer
        self._last_combined: dict[str, int] = {}

        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=DEFAULT_SCAN_INTERVAL),
        )

    async def _async_update_data(self) -> dict[str, Any]:
        """Fetch data from API."""
        try:
            data = await self.client.read_variables()
            _LOGGER.debug("Received data: %s", data)
            
            # Check if tokens have been refreshed and update config entry
            if (
                self.client.refresh_token
                != self.config_entry.data.get("refresh_token")
            ):
                _LOGGER.debug("Updating stored refresh token")
                new_data = {
                    **self.config_entry.data,
                    "refresh_token": self.client.refresh_token,
                    "access_token": self.client.access_token,
                }
                self.hass.config_entries.async_update_entry(
                    self.config_entry, data=new_data
                )

            return self._keep_last_values(data)

        except DimplexAuthError as err:
            # Stops polling and starts the reauth flow instead of retrying
            # forever with a refresh token that can no longer work.
            raise ConfigEntryAuthFailed(f"Authentication error: {err}") from err
        except DimplexApiError as err:
            _LOGGER.error("API error: %s", err)
            raise UpdateFailed(f"API error: {err}") from err

    def _keep_last_values(self, data: dict[str, Any]) -> dict[str, Any]:
        """Fill the gaps of a partial cloud answer with the last known values.

        Without this, one incomplete answer turns the entities unknown until
        the next poll. A variable without a value for longer than
        MAX_MISSED_POLLS does turn unknown.
        """
        # Not part of the loop below: a variable that was left out for longer is
        # no longer in self.data when it comes back.
        for variable_id in list(self._missed_polls):
            if (data.get(variable_id) or {}).get("value") is not None:
                del self._missed_polls[variable_id]

        for variable_id, last in (self.data or {}).items():
            if (data.get(variable_id) or {}).get("value") is not None:
                continue
            if (last or {}).get("value") is None:
                continue
            missed = self._missed_polls.get(variable_id, 0) + 1
            if missed <= MAX_MISSED_POLLS:
                self._missed_polls[variable_id] = missed
                data[variable_id] = last
        return data

    @callback
    def async_add_supported(
        self,
        async_add_entities: AddEntitiesCallback,
        candidates: list[tuple[str, Callable[[], Entity]]],
    ) -> None:
        """Add the entities whose variable this heat pump supports.

        Heat pumps differ in what they have (ventilation, cooling, room
        control, ...), and the cloud tells which variables a device supports.
        The others are added later if they ever deliver a value.
        """
        pending = [c for c in candidates if not self.is_supported(c[0])]
        async_add_entities(
            create() for variable_id, create in candidates
            if self.is_supported(variable_id)
        )

        @callback
        def _add_late() -> None:
            ready = [c for c in pending if self.get_value(c[0]) is not None]
            for candidate in ready:
                pending.remove(candidate)
            if ready:
                async_add_entities(create() for _, create in ready)

        self.config_entry.async_on_unload(self.async_add_listener(_add_late))

    def is_supported(self, variable_id: str) -> bool:
        """Return False if the controller does not know the variable.

        The cloud answers such variables with a per-variable status of 400
        (unknown) or 406 (not supported by the device).
        """
        return ((self.data or {}).get(variable_id) or {}).get("status") not in (400, 406)

    def get_value(
        self,
        variable_id: str,
        scale: float = 1.0,
        default: Any = None,
    ) -> Any:
        """Get a value from the coordinator data."""
        if self.data is None:
            return default

        try:
            raw_value = (self.data.get(variable_id) or {}).get("value")
            if raw_value is None:
                return default
            
            if scale != 1.0:
                return round(float(raw_value) * scale, 4)
            return raw_value
        except (KeyError, TypeError, ValueError) as err:
            _LOGGER.debug(
                "Error getting value for %s: %s",
                variable_id,
                err,
            )
            return default

    def get_combined_value(
        self,
        low_variable_id: str,
        high_variable_id: str,
        scale: float = 1.0,
        default: Any = None,
    ) -> Any:
        """Return a counter split across a low word (0-9999) and a high word.

        Some energy/heat meters store the value across two registers: a low
        word counting 0-9999 and a separate high word counting the x10000
        steps. The real value is ``high * 10000 + low``. The high word counts as
        0 only if the device does not support it.

        Both words must come from the same answer. Around a rollover of the low
        word, an old and a new word together are wrong by 10000, and the way
        back looks like a meter reset in the statistics. So while one of them is
        bridged (see _keep_last_values), the last complete value is kept.
        """
        low = self.get_value(low_variable_id)
        if low is None:
            return default

        high = self.get_value(high_variable_id)
        if high is None:
            if self.is_supported(high_variable_id):
                return default
            high = 0
        try:
            combined = int(high) * 10000 + int(low)
        except (TypeError, ValueError) as err:
            _LOGGER.debug(
                "Error combining values for %s/%s: %s",
                low_variable_id,
                high_variable_id,
                err,
            )
            return default

        if low_variable_id in self._missed_polls or high_variable_id in self._missed_polls:
            combined = self._last_combined.get(low_variable_id)
            if combined is None:
                return default
        else:
            self._last_combined[low_variable_id] = combined

        if scale != 1.0:
            return combined * scale
        return combined

    def get_mapped_value(
        self,
        variable_id: str,
        mapping: dict[str, str],
        default: str = "Unknown",
    ) -> str:
        """Get a mapped value from the coordinator data."""
        raw_value = self.get_value(variable_id)
        if raw_value is None:
            return default
        return mapping.get(str(raw_value), str(raw_value))
