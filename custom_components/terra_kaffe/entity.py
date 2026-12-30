"""Base entity for Terra Kaffe."""

from __future__ import annotations

from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .coordinator import TerraKaffeDataUpdateCoordinator


class TerraKaffeEntity(CoordinatorEntity[TerraKaffeDataUpdateCoordinator]):
    """Base entity for Terra Kaffe entities."""

    _attr_has_entity_name = True
    # The cloud keeps serving the last reported state after a machine drops
    # off. Entities that still make sense then set this to False.
    _requires_connection = True

    def __init__(
        self,
        coordinator: TerraKaffeDataUpdateCoordinator,
        unique_id_suffix: str,
    ) -> None:
        """Initialize the entity."""
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.device_id}_{unique_id_suffix}"

    @property
    def available(self) -> bool:
        """Unavailable while the machine is offline, not stuck on old values."""
        if not super().available:
            return False
        return not self._requires_connection or self.coordinator.data.online

    @property
    def device_info(self) -> DeviceInfo:
        """Return device information."""
        return self.coordinator.device_info
