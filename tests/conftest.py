"""Common fixtures for the Switch Fan tests."""

from collections.abc import Generator
from unittest.mock import AsyncMock, patch

import pytest

from tests.helpers import MockSwitch, get_mock_switch_entities


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations: None) -> None:
    """Load the integration from custom_components/ in every test."""


@pytest.fixture
def mock_switch_entities() -> list[MockSwitch]:
    """Return mocked switch entities."""
    return get_mock_switch_entities()


@pytest.fixture
def mock_setup_entry() -> Generator[AsyncMock]:
    """Override async_setup_entry."""
    with patch(
        "custom_components.switch_fan.async_setup_entry", return_value=True
    ) as mock_setup_entry:
        yield mock_setup_entry
