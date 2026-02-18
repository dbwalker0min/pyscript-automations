from typing import Any
from stubs.pyscript_generated import light
from stubs.pyscript_builtins import state

from datetime import time, datetime
from typing import Union

def time_between(t_start: time | str, t_end: time | str) -> bool:
    """Return True if the current time is in the half-open interval [t_start, t_end),
    correctly handling intervals that cross midnight.
    If start == end, the interval is empty. This will always evaluate false.
    """
    t = datetime.now().time()
    log.info(f'{t_start=}, {t_end=}')
    ts: time = get_time(t_start)
    te: time = get_time(t_end)
    if ts <= te:  # normal (or empty) interval
        return ts <= t < te
    else:  # crosses midnight
        return t >= ts or t < te

def get_time(time_field: Union[time, str]) -> time:
    """Return a datetime.time from either a time object or an input_datetime entity id."""
    if isinstance(time_field, time):
        return time_field

    try:
        value_str = state.get(time_field)  # e.g. "21:00:00" or "2026-02-17 21:00:00"
    except NameError:
        log.error(f"HA state '{time_field}' not defined")
        raise

    s = str(value_str)

    try:
        # time-only input_datetime
        if "-" not in s:
            return time.fromisoformat(s)

        # date+time input_datetime (common HA format has a space)
        return datetime.fromisoformat(s.replace(" ", "T")).time()
    except ValueError as exc:
        raise ValueError(f"HA state '{time_field}' is not a parseable input_datetime: {s!r}") from exc

def get_int(int_field: int | str) -> int:
    """Get the brightness given an integer or name of an `input_number` helper"""
    assert isinstance(int_field, int) or isinstance(int_field, str), 'Wrong type'
    if isinstance(int_field, int):
        return int_field

    # Try to treat it as a path to a helper
    try:
        return state.get(int_field).as_int(0)
    except NameError as exc:
        log.error(f"HA State '{int_field}' not defined")
        raise exc

class SetterGetter:
    def __init__(self, var_name: str):
        self._var_name = var_name
        
    def get(self, attr: str, default: Any = None) -> Any:
        """Get a state attribute"""
        attrs = state.getattr(self._var_name) or {}
        return attrs.get(attr, default)
        return state.getattr(self._var_name).get(attr)

    def set(self, attr: str, value: Any) -> None:
        """Set a state attribute"""
        state.setattr(f'{self._var_name}.{attr}', value)
    
    def get_time(self, attr: str) -> time:
        """Get a time attribute, which can be either a literal time or an input_datetime helper."""
        return get_time(self.get(attr))

    def lamp_control(self, new_state: bool, is_day: bool) -> None:
        """Control the lamp"""
        if new_state:
            brightness = get_int(self.get('brightness_day' if is_day else 'brightness_night'))
            light.turn_on(entity_id=self.get('light_entity'), brightness=brightness, transition=1)
            self.set('day_mode', is_day)
        else:
            light.turn_off(entity_id=self.get('light_entity'))
