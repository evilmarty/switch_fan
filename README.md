# switch_fan

A Home Assistant helper that combines multiple switches and lights into a fan entity.

Requires Home Assistant 2026.8.0 or newer.

## Installation

There are two ways this integration can be installed into [Home Assistant](https://www.home-assistant.io).

The easiest way is to install the integration using [HACS](https://hacs.xyz).

Alternatively, installation can be done manually by copying the files in this repository into the custom_components directory in the HA configuration directory:

1. Open the configuration directory of your HA configuration.
2. If you do not have a custom_components directory, you need to create it.
3. In the custom_components directory create a new directory called combined_energy.
4. Copy all the files from the custom_components/switch_fan/ directory in this repository into the switch_fan directory.
5. Restart Home Assistant
6. Add the integration to Home Assistant (see `Configuration`)

### Configuration

After you have installed the custom component (see above):

1. Goto the Settings -> Devices & Services -> Helpers
2. On the bottom right of the page, click on the + Create Helper sign to add a new fan.
3. Search for Switch Fan. (If you don't see it, try refreshing your browser page to reload the cache.)
4. Supply a name for the new fan and select all the entities to be used by the fan. The order is **very** important as it is used to determine the speed of the fan. The ordering it slowest to fastest (top to bottom).
5. Click Submit to add the fan.

Optionally select a device to associate the fan with. The fan is linked to that
device without taking ownership of it. Changing or clearing the device selection
updates the association and removes stale devices previously created by the helper.

### Controllers that switch speeds themselves

Some fan controllers turn the previous speed off by themselves when you turn on
another speed. If yours does, select **Controller turns the previous speed off
by itself** when you create the fan, or later in its options. The fan then only
turns on the new speed's switch when the speed changes, instead of also turning
off the other speed switches, which can make such a controller stay on its
current speed. Turning the fan off still turns all its switches off.

### Remembering the last speed

The fan remembers the last speed it ran at, whether that speed was set through
the fan or by switching one of its entities directly. Turning the fan on without
specifying a speed resumes that speed instead of always starting at the slowest.
If no speed has been remembered yet, the fan starts at the slowest speed. The
remembered speed is kept across Home Assistant restarts and is shown in the
`last_percentage` attribute.
