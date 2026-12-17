"""Config flow for the WWS integration."""

from collections.abc import Mapping
from typing import Any, override

import probatio
from pyenergiedock import DynamiT, EdAuthError, EdError

from homeassistant.config_entries import ConfigFlow as HAConfigFlow, ConfigFlowResult
from homeassistant.const import CONF_PASSWORD, CONF_USERNAME
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .const import DOMAIN, REGISTER_URL

STEP_USER_DATA_SCHEMA = probatio.Schema(
    {
        probatio.Required(CONF_USERNAME): probatio.All(
            cv.string, probatio.Length(min=1)
        ),
        probatio.Required(probatio.Secret(CONF_PASSWORD)): probatio.All(
            cv.string, probatio.Length(min=1)
        ),
    }
)


class ConfigFlow(HAConfigFlow, domain=DOMAIN):
    """Handle a config flow for WWS."""

    VERSION = 1

    @override
    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Handle the login step."""
        errors: dict[str, str] = {}

        if user_input is not None:
            try:
                async with DynamiT(
                    username=user_input[CONF_USERNAME],
                    password=user_input[CONF_PASSWORD],
                    session=async_get_clientsession(self.hass),
                    api_name="WWS",
                ) as client:
                    await client.async_login()
            except EdAuthError:
                errors["base"] = "invalid_auth"
            except EdError, TimeoutError:
                errors["base"] = "cannot_connect"
            else:
                await self.async_set_unique_id(user_input[CONF_USERNAME].lower())
                self._abort_if_unique_id_configured()
                return self.async_create_entry(
                    title="WestfalenWIND Ökostrom smart", data=user_input
                )

        return self.async_show_form(
            step_id="user",
            data_schema=STEP_USER_DATA_SCHEMA,
            errors=errors,
            description_placeholders={"register_url": REGISTER_URL},
        )

    async def async_step_reauth(
        self, entry_data: Mapping[str, Any]
    ) -> ConfigFlowResult:
        """Handle reauthentication when the API credentials are rejected."""
        return await self.async_step_reauth_confirm()

    async def async_step_reauth_confirm(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Confirm reauthentication and validate updated credentials."""
        errors: dict[str, str] = {}

        if user_input is not None:
            try:
                async with DynamiT(
                    username=user_input[CONF_USERNAME],
                    password=user_input[CONF_PASSWORD],
                    session=async_get_clientsession(self.hass),
                    api_name="WWS",
                ) as client:
                    await client.async_login()
            except EdAuthError:
                errors["base"] = "invalid_auth"
            except EdError, TimeoutError:
                errors["base"] = "cannot_connect"
            else:
                await self.async_set_unique_id(user_input[CONF_USERNAME].lower())
                self._abort_if_unique_id_mismatch()

                return self.async_update_reload_and_abort(
                    self._get_reauth_entry(), data_updates=user_input
                )

        return self.async_show_form(
            step_id="reauth_confirm",
            data_schema=self.add_suggested_values_to_schema(
                STEP_USER_DATA_SCHEMA,
                {CONF_USERNAME: self._get_reauth_entry().data[CONF_USERNAME]},
            ),
            errors=errors,
        )
