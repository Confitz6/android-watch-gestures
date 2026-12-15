"""Event helpers for Android Watch Gestures."""

from homeassistant.core import HomeAssistant

from .const import EVENT_GESTURE


def async_fire_gesture_event(
    hass: HomeAssistant,
    gesture: str,
    target: str,
    source: str = "android_watch_gestures",
) -> None:
    """Fire a Home Assistant bus event for a watch gesture."""
    hass.bus.async_fire(
        EVENT_GESTURE,
        {
            "gesture": gesture,
            "target": target,
            "source": source,
        },
    )