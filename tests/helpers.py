"""Test helpers for the Switch Fan tests."""

from typing import Any

from homeassistant.components.switch import SwitchDeviceClass, SwitchEntity
from homeassistant.const import STATE_OFF, STATE_ON


class MockSwitch(SwitchEntity):
    """Mocked switch entity (as in Home Assistant core's switch test helpers)."""

    _attr_device_class = SwitchDeviceClass.SWITCH

    def __init__(self, name: str | None, state: str) -> None:
        """Initialize the mock switch entity."""
        self._attr_name = name
        self._attr_is_on = state == STATE_ON

    def turn_on(self, **kwargs: Any) -> None:
        """Turn the entity on."""
        self._attr_is_on = True

    def turn_off(self, **kwargs: Any) -> None:
        """Turn the entity off."""
        self._attr_is_on = False


def get_mock_switch_entities() -> list[MockSwitch]:
    """Return a list of mock switch entities."""
    return [
        MockSwitch("AC", STATE_ON),
        MockSwitch("AC", STATE_OFF),
        MockSwitch(None, STATE_OFF),
    ]
