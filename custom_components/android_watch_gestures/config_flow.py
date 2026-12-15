"""Config flow for Android Watch Gestures."""

from homeassistant import config_entries
from homeassistant.data_entry_flow import FlowResult

from .const import DOMAIN


class AndroidWatchGesturesConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Android Watch Gestures."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict | None = None
    ) -> FlowResult:
        """Handle the initial step."""
        if self._async_current_entries():
            return self.async_abort(reason="single_instance_allowed")

        if user_input is not None:
            return self.async_create_entry(title="Android Watch Gestures", data={})

        return self.async_show_form(step_id="user")