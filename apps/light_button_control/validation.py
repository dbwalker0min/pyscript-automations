import voluptuous as vol
from homeassistant.helpers import config_validation as cv
from datetime import time

"""
This is a schema for validating the configuration of the light button control integration. It ensures that the user provides the necessary information in the correct format, such as the light entity, button topic, and optional parameters for time and brightness settings.
"""

_LIGHT_BUTTON_CONFIG = vol.Schema(
    {
        vol.Required("light_entity"): cv.entity_domain('light'),
        vol.Required("button_topic"): cv.string,

        # allow either an entity_id (helper) or a literal time
        vol.Optional("start_time", default="08:00"): 
            vol.Any(cv.time, cv.entity_domain('input_datetime')),
        vol.Optional("end_time", default="21:00"):   
            vol.Any(cv.time, cv.entity_domain('input_datetime')),

        vol.Optional("brightness_day", default=255): vol.Any(
            vol.All(cv.string, cv.entity_domain('input_number')), 
            vol.All(vol.Coerce(int), vol.Range(min=0, max=255)),
        ),
        vol.Optional("brightness_night", default=50): vol.Any(
            vol.All(cv.string, cv.entity_domain('input_number')),
            vol.All(vol.Coerce(int), vol.Range(min=0, max=255)),
        ),
    }
)

CONFIG_SCHEMA = vol.Schema(
    [
        {
            cv.string: _LIGHT_BUTTON_CONFIG
        }
    ]
)
