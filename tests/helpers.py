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


class InterlockedSwitch(SwitchEntity):
    """Speed switch of a controller that turns the other speeds off by itself.

    Counts the turn_off commands it receives, so tests can check that the fan
    leaves the switch-off to the controller.
    """

    def __init__(self, name: str, group: list["InterlockedSwitch"]) -> None:
        """Initialize the switch as off, as a member of the interlock group."""
        self._attr_name = name
        self._attr_is_on = False
        self.group = group
        self.turn_off_calls = 0
        group.append(self)

    async def async_turn_on(self, **kwargs: Any) -> None:
        """Turn this speed on; the controller turns the other speeds off."""
        for other in self.group:
            if other is not self and other.is_on:
                other._attr_is_on = False
                other.async_write_ha_state()
        self._attr_is_on = True
        self.async_write_ha_state()

    async def async_turn_off(self, **kwargs: Any) -> None:
        """Turn this speed off."""
        self.turn_off_calls += 1
        self._attr_is_on = False
        self.async_write_ha_state()


def get_interlocked_switches() -> list[InterlockedSwitch]:
    """Return the low, medium and high switches of one interlocked controller."""
    group: list[InterlockedSwitch] = []
    return [InterlockedSwitch(name, group) for name in ("low", "medium", "high")]
