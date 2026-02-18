from typing import Any, Literal
from datetime import datetime
from pyscript_builtins import StateVal

class acwd:

    @staticmethod
    def import_hourly_data(*, date: datetime, granularity: Literal['', 'hourly', 'quarter_hourly']='hourly'):
        """Import hourly water usage data for a specific date into long-term statistics for the Energy Dashboard.

        Args:
            date: Date to import data for (YYYY-MM-DD). Must be at least 1 day ago due to ACWD's reporting delay. Example: 2025-12-01
            granularity: Data granularity to import"""
        ...

    @staticmethod
    def import_daily_data(*, start_date: datetime, end_date: datetime):
        """Import daily water usage data for a date range into long-term statistics.

        Args:
            start_date: Start date for import (YYYY-MM-DD) Example: 2025-11-01
            end_date: End date for import (YYYY-MM-DD) Example: 2025-11-30"""
        ...

class alarm_control_panel:

    @staticmethod
    def alarm_disarm(*, entity_id: str, code: str | None=None):
        """

        Args:
            entity_id: Entity ID
            code:  Example: 1234"""
        ...

    @staticmethod
    def alarm_arm_home(*, entity_id: str, code: str | None=None):
        """

        Args:
            entity_id: Entity ID
            code:  Example: 1234"""
        ...

    @staticmethod
    def alarm_arm_away(*, entity_id: str, code: str | None=None):
        """

        Args:
            entity_id: Entity ID
            code:  Example: 1234"""
        ...

    @staticmethod
    def alarm_arm_night(*, entity_id: str, code: str | None=None):
        """

        Args:
            entity_id: Entity ID
            code:  Example: 1234"""
        ...

    @staticmethod
    def alarm_arm_vacation(*, entity_id: str, code: str | None=None):
        """

        Args:
            entity_id: Entity ID
            code:  Example: 1234"""
        ...

    @staticmethod
    def alarm_arm_custom_bypass(*, entity_id: str, code: str | None=None):
        """

        Args:
            entity_id: Entity ID
            code:  Example: 1234"""
        ...

    @staticmethod
    def alarm_trigger(*, entity_id: str, code: str | None=None):
        """

        Args:
            entity_id: Entity ID
            code:  Example: 1234"""
        ...

class _automation_state(StateVal):
    current: int
    id: str
    last_triggered: datetime
    max: int
    mode: str
    restored: bool
    supported_features: int

    def trigger(self, skip_condition: bool):
        ...

    def toggle(self):
        ...

    def turn_on(self):
        ...

    def turn_off(self, stop_actions: bool):
        ...

class automation:
    allow_export: _automation_state
    stop_export: _automation_state
    send_message_when_battery_charged: _automation_state
    manage_today_hi_lo_combined: _automation_state
    auto_open_garage_david: _automation_state
    open_garage_on_arrival_with_enable_toggle_and_timeout_2: _automation_state
    control_car_charging_from_solar: _automation_state
    appliance_notifications_actions: _automation_state
    battery_soc_controlled_lamp_discrete_colors: _automation_state
    front_porch_light_automation: _automation_state
    control_door_lock_2: _automation_state
    auto_open_david: _automation_state
    auto_close_garage_door_if_no_one_is_home: _automation_state
    garage_blueprint_under_test: _automation_state
    garage_blueprint_test_harness: _automation_state
    battery_soc_controlled_lamp_discrete_colors_3: _automation_state
    hall_light_autmoation: _automation_state
    control_a_light_from_multiple_presence_sensors: _automation_state
    incentive_spirometer_is_tracker: _automation_state
    christmas_tree_rf_controller_mode_brightness_reset: _automation_state
    stairs_light_control: _automation_state
    control_christmas_and_front_porch_light: _automation_state
    tv_auto_off: _automation_state
    bedside_light: _automation_state
    julia_s_office_light: _automation_state
    office_2_snzb_01p_controls_office_2_lamp: _automation_state

    @staticmethod
    def trigger(*, entity_id: str, skip_condition: bool=True):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_on(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_off(*, entity_id: str, stop_actions: bool=True):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def reload():
        ...

class backup:

    @staticmethod
    def create_automatic():
        ...

class _binary_sensor_state(StateVal):
    ...

class binary_sensor:
    door_1_operational_problem: _binary_sensor_state
    remote_ui: _binary_sensor_state
    front_yard_connectivity: _binary_sensor_state
    front_yard_rain: _binary_sensor_state
    julia_s_iphone_2_focus: _binary_sensor_state
    my_home_backup_capable: _binary_sensor_state
    my_home_grid_services_active: _binary_sensor_state
    my_home_storm_watch_active: _binary_sensor_state
    my_home_grid_services_enabled: _binary_sensor_state
    heat_pump_water_heater_running: _binary_sensor_state
    zigbee2mqtt_bridge_connection_state: _binary_sensor_state
    davids_iphone_11_focus: _binary_sensor_state
    garage_motion_occupancy: _binary_sensor_state
    garage_c3_1_charger_status: _binary_sensor_state
    garage_c3_1_radar_output: _binary_sensor_state
    garage_c3_1_presence: _binary_sensor_state
    garage_c3_1_motion: _binary_sensor_state
    garage_c3_1_still_target: _binary_sensor_state
    motion_sensor_plus_eec694_charger_status: _binary_sensor_state
    motion_sensor_plus_eec694_radar_output: _binary_sensor_state
    motion_sensor_plus_eec694_presence: _binary_sensor_state
    motion_sensor_plus_eec694_motion: _binary_sensor_state
    motion_sensor_plus_eec694_still_target: _binary_sensor_state
    front_door_sensor_contact: _binary_sensor_state
    front_door_sensor_battery_low: _binary_sensor_state
    front_door_sensor_tamper: _binary_sensor_state
    back_window_sensor_contact: _binary_sensor_state
    back_window_sensor_battery_low: _binary_sensor_state
    back_window_sensor_tamper: _binary_sensor_state
    motion_sensor_plus_ee1700_charger_status: _binary_sensor_state
    motion_sensor_plus_ee1700_radar_output: _binary_sensor_state
    motion_sensor_plus_ee1700_presence: _binary_sensor_state
    motion_sensor_plus_ee1700_motion: _binary_sensor_state
    motion_sensor_plus_ee1700_still_target: _binary_sensor_state
    motion_sensor_plus_f974bc_charger_status: _binary_sensor_state
    motion_sensor_plus_f974bc_radar_output: _binary_sensor_state
    motion_sensor_plus_f974bc_presence: _binary_sensor_state
    motion_sensor_plus_f974bc_motion: _binary_sensor_state
    motion_sensor_plus_f974bc_still_target: _binary_sensor_state
    motion_sensor_plus_f9747c_charger_status: _binary_sensor_state
    motion_sensor_plus_f9747c_radar_output: _binary_sensor_state
    motion_sensor_plus_f9747c_presence: _binary_sensor_state
    motion_sensor_plus_f9747c_motion: _binary_sensor_state
    motion_sensor_plus_f9747c_still_target: _binary_sensor_state
    sonoff_10027bd3d2: _binary_sensor_state
    master_bath_window: _binary_sensor_state
    guest_bath_window: _binary_sensor_state
    garage_entry_door: _binary_sensor_state
    window_and_doors: _binary_sensor_state
    multisensor_7_motion_detection: _binary_sensor_state
    multisensor_7_replace_battery_soon: _binary_sensor_state
    multisensor_7_replace_battery_now: _binary_sensor_state
    multisensor_7_system_software_failure_with_failure_code: _binary_sensor_state
    multisensor_7_ac_mains_disconnected: _binary_sensor_state
    multisensor_7_ac_mains_re_connected: _binary_sensor_state
    ipad_9_focus: _binary_sensor_state
    roku_streambar_headphones_connected: _binary_sensor_state
    roku_streambar_supports_airplay: _binary_sensor_state
    roku_streambar_supports_ethernet: _binary_sensor_state
    roku_streambar_supports_find_remote: _binary_sensor_state
    front_door_motion_occupancy: _binary_sensor_state
    stairs_motion_occupancy: _binary_sensor_state
    julia_office_presense_occupancy: _binary_sensor_state
    internet_connected: _binary_sensor_state
    yale_assure_2_lock_sl_keyed_keypad_current_status_of_the_door: _binary_sensor_state
    yale_assure_2_lock_sl_keyed_keypad_lock_jammed: _binary_sensor_state
    yale_assure_2_lock_sl_keyed_keypad_keypad_temporary_disabled: _binary_sensor_state
    yale_assure_2_lock_sl_keyed_keypad_power_has_been_applied: _binary_sensor_state
    yale_assure_2_lock_sl_keyed_keypad_replace_battery_soon: _binary_sensor_state
    yale_assure_2_lock_sl_keyed_keypad_replace_battery_now: _binary_sensor_state
    yale_assure_2_lock_sl_keyed_keypad_window_door_is_open: _binary_sensor_state
    yale_assure_2_lock_sl_keyed_keypad_window_door_is_closed: _binary_sensor_state
    yale_assure_2_lock_sl_keyed_keypad_window_door_is_open_in_regular_position: _binary_sensor_state
    yale_assure_2_lock_sl_keyed_keypad_window_door_is_open_in_tilt_position: _binary_sensor_state
    yale_assure_2_lock_sl_keyed_keypad_window_door_is_open_2: _binary_sensor_state
    yale_assure_2_lock_sl_keyed_keypad_window_door_is_closed_2: _binary_sensor_state
    test_of_bed_sensor_hardware_test_of_bed_sensor_hardware_pir_sensor: _binary_sensor_state
    span_panel_door_state: _binary_sensor_state
    span_panel_ethernet_link: _binary_sensor_state
    span_panel_wi_fi_link: _binary_sensor_state
    span_panel_cellular_link: _binary_sensor_state
    span_panel_panel_status: _binary_sensor_state

class _button_state(StateVal):
    restored: bool
    supported_features: int

    def press(self):
        ...

class button:
    tailwind_iq3_identify: _button_state
    zigbee2mqtt_bridge_restart: _button_state
    motion_sensor_plus_eec694_autocalibrate_radar_sensor: _button_state
    motion_sensor_plus_ee1700_autocalibrate_radar_sensor: _button_state
    motion_sensor_plus_f974bc_autocalibrate_radar_sensor: _button_state
    motion_sensor_plus_f9747c_autocalibrate_radar_sensor: _button_state
    color_a19_restart: _button_state
    color_a19_identify: _button_state
    multisensor_7_ping: _button_state
    multisensor_7_identify: _button_state
    office_light_1_restart: _button_state
    office_light_1_identify: _button_state
    office_2_restart: _button_state
    office_2_identify: _button_state
    stairs_r_restart: _button_state
    stairs_r_identify: _button_state
    stairs_left_restart: _button_state
    stairs_left_identify: _button_state
    julias_desk_light_restart: _button_state
    julias_desk_light_identify: _button_state
    battery_soc_lamp_identify: _button_state
    battery_soc_lamp_restart: _button_state
    front_porch_candle_restart: _button_state
    front_porch_candle_identify: _button_state
    david_restart: _button_state
    david_identify: _button_state
    lg_webos_tv_cf7f_identify: _button_state
    node_20_ping: _button_state
    u6_pro_restart: _button_state
    usw_flex_mini_restart: _button_state
    walker_home_restart: _button_state
    usw_flex_mini_restart_2: _button_state

    @staticmethod
    def press(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

class calendar:

    @staticmethod
    def create_event(*, entity_id: str, summary: str, description: str | None=None, start_date_time: datetime | None=None, end_date_time: datetime | None=None, start_date: datetime | None=None, end_date: datetime | None=None, location: str | None=None):
        """

        Args:
            entity_id: Entity ID
            summary:  Example: Department Party
            description:  Example: Meeting to provide technical review for 'Phoenix' design.
            start_date_time:  Example: 2022-03-22 20:00:00
            end_date_time:  Example: 2022-03-22 22:00:00
            start_date:  Example: 2022-03-22
            end_date:  Example: 2022-03-23
            location:  Example: Conference Room - F123, Bldg. 002"""
        ...

    @staticmethod
    def get_events(*, entity_id: str, start_date_time: datetime | None=None, end_date_time: datetime | None=None, duration=None) -> dict[str, Any]:
        """

        Args:
            entity_id: Entity ID
            start_date_time:  Example: 2022-03-22 20:00:00
            end_date_time:  Example: 2022-03-22 22:00:00"""
        ...

class _camera_state(StateVal):
    access_token: str
    attribution: str
    entity_picture: str
    last_video_id: int
    motion_detection: bool
    supported_features: int
    video_url: str

    def enable_motion_detection(self):
        ...

    def disable_motion_detection(self):
        ...

    def turn_off(self):
        ...

    def turn_on(self):
        ...

    def snapshot(self, filename: str):
        """

        Args:
            filename:  Example: /tmp/snapshot_{{ entity_id.name }}.jpg"""
        ...

    def play_stream(self, *, media_player: str, format: Literal['', 'hls']='hls'):
        ...

    def record(self, *, filename: str, duration: int=30, lookback: int=0):
        """

        Args:
            filename:  Example: /tmp/snapshot_{{ entity_id.name }}.mp4"""
        ...

class camera:
    front_door_live_view: _camera_state

    @staticmethod
    def enable_motion_detection(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def disable_motion_detection(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_off(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_on(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def snapshot(*, entity_id: str, filename: str):
        """

        Args:
            entity_id: Entity ID
            filename:  Example: /tmp/snapshot_{{ entity_id.name }}.jpg"""
        ...

    @staticmethod
    def play_stream(*, entity_id: str, media_player: str, format: Literal['', 'hls']='hls'):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def record(*, entity_id: str, filename: str, duration: int=30, lookback: int=0):
        """

        Args:
            entity_id: Entity ID
            filename:  Example: /tmp/snapshot_{{ entity_id.name }}.mp4"""
        ...

class _climate_state(StateVal):
    current_humidity: float
    current_temperature: int
    fan_mode: str
    fan_modes: list
    hvac_action: str
    hvac_modes: list
    max_temp: int
    min_temp: int
    preset_mode: str
    preset_modes: list
    supported_features: int
    target_temp_high: Any
    target_temp_low: Any
    temperature: int

    def turn_on(self):
        ...

    def turn_off(self):
        ...

    def toggle(self):
        ...

    def set_hvac_mode(self, hvac_mode: str | None):
        ...

    def set_preset_mode(self, preset_mode: str):
        """

        Args:
            preset_mode:  Example: away"""
        ...

    def set_temperature(self, *, temperature: float | None=None, target_temp_high: float | None=None, target_temp_low: float | None=None, hvac_mode: Literal['', 'off', 'auto', 'cool', 'dry', 'fan_only', 'heat_cool', 'heat'] | None=None):
        ...

    def set_humidity(self, humidity: int):
        ...

    def set_fan_mode(self, fan_mode: str):
        """

        Args:
            fan_mode:  Example: low"""
        ...

    def set_swing_mode(self, swing_mode: str):
        """

        Args:
            swing_mode:  Example: on"""
        ...

    def set_swing_horizontal_mode(self, swing_horizontal_mode: str):
        """

        Args:
            swing_horizontal_mode:  Example: on"""
        ...

class climate:
    downstairs: _climate_state

    @staticmethod
    def turn_on(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_off(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_hvac_mode(*, entity_id: str, hvac_mode: str | None=None):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_preset_mode(*, entity_id: str, preset_mode: str):
        """

        Args:
            entity_id: Entity ID
            preset_mode:  Example: away"""
        ...

    @staticmethod
    def set_temperature(*, entity_id: str, temperature: float | None=None, target_temp_high: float | None=None, target_temp_low: float | None=None, hvac_mode: Literal['', 'off', 'auto', 'cool', 'dry', 'fan_only', 'heat_cool', 'heat'] | None=None):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_humidity(*, entity_id: str, humidity: int):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_fan_mode(*, entity_id: str, fan_mode: str):
        """

        Args:
            entity_id: Entity ID
            fan_mode:  Example: low"""
        ...

    @staticmethod
    def set_swing_mode(*, entity_id: str, swing_mode: str):
        """

        Args:
            entity_id: Entity ID
            swing_mode:  Example: on"""
        ...

    @staticmethod
    def set_swing_horizontal_mode(*, entity_id: str, swing_horizontal_mode: str):
        """

        Args:
            entity_id: Entity ID
            swing_horizontal_mode:  Example: on"""
        ...

class cloud:

    @staticmethod
    def remote_connect():
        ...

    @staticmethod
    def remote_disconnect():
        ...

class conversation:

    @staticmethod
    def process(*, text: str, language: str | None=None, agent_id=None, conversation_id: str | None=None) -> dict[str, Any]:
        """

        Args:
            text:  Example: Turn all lights on
            language:  Example: NL
            agent_id:  Example: homeassistant
            conversation_id:  Example: my_conversation_1"""
        ...

    @staticmethod
    def reload(*, language: str | None=None, agent_id=None):
        """

        Args:
            language:  Example: NL
            agent_id:  Example: homeassistant"""
        ...

class _counter_state(StateVal):
    editable: bool
    initial: int
    minimum: int
    step: int

    def increment(self):
        ...

    def decrement(self):
        ...

    def reset(self):
        ...

    def set_value(self, value: float):
        ...

class counter:
    is_uses_lifetime: _counter_state

    @staticmethod
    def increment(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def decrement(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def reset(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_value(*, entity_id: str, value: float):
        """

        Args:
            entity_id: Entity ID"""
        ...

class _cover_state(StateVal):
    supported_features: int

    def open_cover(self):
        ...

    def close_cover(self):
        ...

    def set_cover_position(self, position: int):
        ...

    def stop_cover(self):
        ...

    def toggle(self):
        ...

    def open_cover_tilt(self):
        ...

    def close_cover_tilt(self):
        ...

    def stop_cover_tilt(self):
        ...

    def set_cover_tilt_position(self, tilt_position: int):
        ...

    def toggle_cover_tilt(self):
        ...

class cover:
    door_1: _cover_state

    @staticmethod
    def open_cover(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def close_cover(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_cover_position(*, entity_id: str, position: int):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def stop_cover(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def open_cover_tilt(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def close_cover_tilt(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def stop_cover_tilt(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_cover_tilt_position(*, entity_id: str, tilt_position: int):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle_cover_tilt(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

class _device_tracker_state(StateVal):
    _is_guest_by_uap: bool
    altitude: float
    ap_mac: str
    battery_level: int
    essid: str
    gps_accuracy: int
    host_name: str
    ip: str
    is_11r: bool
    is_guest: bool
    latitude: float
    longitude: float
    mac: str
    name: str
    oui: str
    qos_policy_applied: bool
    radio: str
    radio_proto: str
    restored: bool
    source_type: str
    supported_features: int
    vertical_accuracy: int
    vlan: int

class device_tracker:
    davids_iphone_11: _device_tracker_state
    ipad_8: _device_tracker_state
    julia_s_iphone_2: _device_tracker_state
    garage_test_tracker: _device_tracker_state
    garage_test_tracker_2: _device_tracker_state
    david_s_iphone: _device_tracker_state
    lifx_white_6b9d42: _device_tracker_state
    unifi_default_6e_34_44_a7_b1_fd: _device_tracker_state
    motion_sensor_eec6e0: _device_tracker_state
    julia_iphone_wifi: _device_tracker_state
    unifi_default_8a_57_db_c2_6d_71: _device_tracker_state
    ipad_2: _device_tracker_state
    unifi_default_a6_11_82_5b_33_3e: _device_tracker_state

    @staticmethod
    def see(*, mac: str | None=None, dev_id: str | None=None, host_name: str | None=None, location_name: str | None=None, gps: Any | None=None, gps_accuracy: float | None=None, battery: int | None=None):
        """

        Args:
            mac:  Example: FF:FF:FF:FF:FF:FF
            dev_id:  Example: phonedave
            host_name:  Example: Dave
            location_name:  Example: home
            gps:  Example: [51.509802, -0.086692]"""
        ...

class _event_state(StateVal):
    attribution: str
    backup_stage: Any
    event_type: str
    event_types: list
    failed_reason: Any

class event:
    backup_automatic_backup: _event_state
    front_door_ding: _event_state
    front_door_motion: _event_state

class fan:

    @staticmethod
    def turn_on(*, entity_id: str, percentage: int | None=None, preset_mode: str | None=None):
        """

        Args:
            entity_id: Entity ID
            preset_mode:  Example: auto"""
        ...

    @staticmethod
    def turn_off(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def increase_speed(*, entity_id: str, percentage_step: int | None=None):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def decrease_speed(*, entity_id: str, percentage_step: int | None=None):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def oscillate(*, entity_id: str, oscillating: bool):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_direction(*, entity_id: str, direction: Literal['', 'forward', 'reverse']):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_percentage(*, entity_id: str, percentage: int):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_preset_mode(*, entity_id: str, preset_mode: str):
        """

        Args:
            entity_id: Entity ID
            preset_mode:  Example: auto"""
        ...

class ffmpeg:

    @staticmethod
    def start(*, entity_id: str | None=None):
        ...

    @staticmethod
    def stop(*, entity_id: str | None=None):
        ...

    @staticmethod
    def restart(*, entity_id: str | None=None):
        ...

class file:

    @staticmethod
    def read_file(*, file_name: str | None=None, file_encoding: Literal['', 'JSON', 'YAML'] | None=None) -> dict[str, Any]:
        """

        Args:
            file_name:  Example: www/my_file.json
            file_encoding:  Example: JSON"""
        ...

class frontend:

    @staticmethod
    def set_theme(*, name=None, name_dark=None):
        """

        Args:
            name:  Example: default
            name_dark:  Example: default"""
        ...

    @staticmethod
    def reload_themes():
        ...

class group:

    @staticmethod
    def reload():
        ...

    @staticmethod
    def set(*, object_id: str, name: str | None=None, icon: str | None=None, entities: str | None=None, add_entities: str | None=None, remove_entities: str | None=None, all: bool | None=None):
        """

        Args:
            object_id:  Example: test_group
            name:  Example: My test group
            icon:  Example: mdi:camera
            entities:  Example: domain.entity_id1, domain.entity_id2
            add_entities:  Example: domain.entity_id1, domain.entity_id2
            remove_entities:  Example: domain.entity_id1, domain.entity_id2"""
        ...

    @staticmethod
    def remove(*, object_id: Any):
        """

        Args:
            object_id:  Example: test_group"""
        ...

class hassio:

    @staticmethod
    def addon_start(*, addon):
        """

        Args:
            addon:  Example: core_ssh"""
        ...

    @staticmethod
    def addon_stop(*, addon):
        """

        Args:
            addon:  Example: core_ssh"""
        ...

    @staticmethod
    def addon_restart(*, addon):
        """

        Args:
            addon:  Example: core_ssh"""
        ...

    @staticmethod
    def addon_stdin(*, addon):
        """

        Args:
            addon:  Example: core_ssh"""
        ...

    @staticmethod
    def host_shutdown():
        ...

    @staticmethod
    def host_reboot():
        ...

    @staticmethod
    def backup_full(*, name: str | None=None, password: str | None=None, compressed: bool=True, location=None, homeassistant_exclude_database: bool=False):
        """

        Args:
            name:  Example: Backup 1
            password:  Example: password
            location:  Example: my_backup_mount"""
        ...

    @staticmethod
    def backup_partial(*, homeassistant: bool | None=None, homeassistant_exclude_database: bool=False, addons: Any | None=None, folders: Any | None=None, name: str | None=None, password: str | None=None, compressed: bool=True, location=None):
        """

        Args:
            addons:  Example: ['core_ssh', 'core_samba', 'core_mosquitto']
            folders:  Example: ['homeassistant', 'share']
            name:  Example: Partial backup 1
            password:  Example: password
            location:  Example: my_backup_mount"""
        ...

    @staticmethod
    def restore_full(*, slug: str, password: str | None=None):
        """

        Args:
            password:  Example: password"""
        ...

    @staticmethod
    def restore_partial(*, slug: str, homeassistant: bool | None=None, folders: Any | None=None, addons: Any | None=None, password: str | None=None):
        """

        Args:
            folders:  Example: ['homeassistant', 'share']
            addons:  Example: ['core_ssh', 'core_samba', 'core_mosquitto']
            password:  Example: password"""
        ...

class homeassistant:

    @staticmethod
    def save_persistent_states():
        ...

    @staticmethod
    def turn_off(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_on(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def stop():
        ...

    @staticmethod
    def restart():
        ...

    @staticmethod
    def check_config():
        ...

    @staticmethod
    def update_entity(*, entity_id: str):
        ...

    @staticmethod
    def reload_core_config():
        ...

    @staticmethod
    def set_location(*, latitude: float, longitude: float, elevation: float | None=None):
        """

        Args:
            latitude:  Example: 32.87336
            longitude:  Example: 117.22743
            elevation:  Example: 120"""
        ...

    @staticmethod
    def reload_custom_templates():
        ...

    @staticmethod
    def reload_config_entry(*, entity_id: str, entry_id: str | None=None):
        """

        Args:
            entity_id: Entity ID
            entry_id:  Example: 8955375327824e14ba89e4b29cc3ec9a"""
        ...

    @staticmethod
    def reload_all():
        ...

class homekit:

    @staticmethod
    def reset_accessory(*, entity_id: str):
        ...

    @staticmethod
    def unpair(*, device_id):
        ...

    @staticmethod
    def reload():
        ...

class humidifier:

    @staticmethod
    def turn_on(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_off(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_mode(*, entity_id: str, mode: str):
        """

        Args:
            entity_id: Entity ID
            mode:  Example: away"""
        ...

    @staticmethod
    def set_humidity(*, entity_id: str, humidity: int):
        """

        Args:
            entity_id: Entity ID"""
        ...

class image:

    @staticmethod
    def snapshot(*, entity_id: str, filename: str):
        """

        Args:
            entity_id: Entity ID
            filename:  Example: /tmp/image_snapshot.jpg"""
        ...

class import_statistics:

    @staticmethod
    def import_from_file(*, filename: str, define_import_format=None, use_different_timezone_than_home_assistant=None):
        """

        Args:
            filename:  Example: statisticdata.tsv"""
        ...

    @staticmethod
    def import_from_json():
        ...

    @staticmethod
    def export_statistics(*, filename: str, filter_exported_data=None, define_export_format=None, use_different_timezone_than_home_assistant=None):
        """

        Args:
            filename:  Example: exported_statistics.tsv"""
        ...

class _input_boolean_state(StateVal):
    editable: bool

    def turn_on(self):
        ...

    def turn_off(self):
        ...

    def toggle(self):
        ...

class _input_button_state(StateVal):
    editable: bool

    def press(self):
        ...

class _input_datetime_state(StateVal):
    day: int
    editable: bool
    has_date: bool
    has_time: bool
    hour: int
    minute: int
    month: int
    second: int
    timestamp: float
    year: int

    def set_datetime(self, *, date: str | None=None, time: str | None=None, datetime: str | None=None, timestamp: float | None=None):
        '''

        Args:
            date:  Example: "2019-04-20"
            time:  Example: "05:04:20"
            datetime:  Example: "2019-04-20 05:04:20"'''
        ...

class _input_number_state(StateVal):
    editable: bool
    initial: Any
    max: float
    min: float
    mode: str
    step: float
    unit_of_measurement: str

    def set_value(self, value: float):
        ...

    def increment(self):
        ...

    def decrement(self):
        ...

class _input_select_state(StateVal):
    editable: bool
    options: list

    def select_first(self):
        ...

    def select_last(self):
        ...

    def select_next(self, cycle: bool):
        ...

    def select_option(self, option: str):
        '''

        Args:
            option:  Example: "Item A"'''
        ...

    def select_previous(self, cycle: bool):
        ...

    def set_options(self, options: str):
        """

        Args:
            options:  Example: ["Item A", "Item B", "Item C"]"""
        ...

class input_boolean:
    auto_garage_open_david: _input_boolean_state
    auto_garage_open_julia: _input_boolean_state
    battery_full_armed: _input_boolean_state
    test_enable: _input_boolean_state
    charge_at_midnight: _input_boolean_state
    mute_is_notifications_for_today: _input_boolean_state

    @staticmethod
    def reload():
        ...

    @staticmethod
    def turn_on(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_off(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

class input_button:
    log_is_session: _input_button_state
    christmas_tree_reset: _input_button_state

    @staticmethod
    def reload():
        ...

    @staticmethod
    def press(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

class input_datetime:
    last_is_use: _input_datetime_state
    last_is_notification_time: _input_datetime_state

    @staticmethod
    def reload():
        ...

    @staticmethod
    def set_datetime(*, entity_id: str, date: str | None=None, time: str | None=None, datetime: str | None=None, timestamp: float | None=None):
        '''

        Args:
            entity_id: Entity ID
            date:  Example: "2019-04-20"
            time:  Example: "05:04:20"
            datetime:  Example: "2019-04-20 05:04:20"'''
        ...

class input_number:
    today_high: _input_number_state
    today_low: _input_number_state
    test_percentage: _input_number_state
    battery_soc_lamp_brightness: _input_number_state
    christmas_tree_brightness: _input_number_state
    christmas_tree_state: _input_number_state

    @staticmethod
    def reload():
        ...

    @staticmethod
    def set_value(*, entity_id: str, value: float):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def increment(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def decrement(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

class input_select:
    test_person_away_home: _input_select_state
    test_lock: _input_select_state
    christmas_tree_mode: _input_select_state

    @staticmethod
    def reload():
        ...

    @staticmethod
    def select_first(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def select_last(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def select_next(*, entity_id: str, cycle: bool=True):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def select_option(*, entity_id: str, option: str):
        '''

        Args:
            entity_id: Entity ID
            option:  Example: "Item A"'''
        ...

    @staticmethod
    def select_previous(*, entity_id: str, cycle: bool=True):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_options(*, entity_id: str, options: str):
        """

        Args:
            entity_id: Entity ID
            options:  Example: ["Item A", "Item B", "Item C"]"""
        ...

class input_text:

    @staticmethod
    def reload():
        ...

    @staticmethod
    def set_value(*, entity_id: str, value: str):
        """

        Args:
            entity_id: Entity ID
            value:  Example: This is an example text"""
        ...

class lifx:

    @staticmethod
    def effect_colorloop(*, entity_id: str, brightness: int | None=None, brightness_pct: int | None=None, saturation_min: int=80, saturation_max: int=100, transition: int | None=None, period: int=60, change: int=20, spread: int=30, power_on: bool=True):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def effect_flame(*, entity_id: str, speed: int=3, power_on: bool=True):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def effect_morph(*, entity_id: str, speed: int=3, palette: Any | None=None, theme: Literal['', 'autumn', 'blissful', 'bias_lighting', 'calaveras', 'cheerful', 'christmas', 'dream', 'energizing', 'epic', 'evening', 'exciting', 'fantasy', 'focusing', 'gentle', 'halloween', 'hanukkah', 'holly', 'hygge', 'independence', 'intense', 'love', 'kwanzaa', 'mellow', 'party', 'peaceful', 'powerful', 'proud', 'pumpkin', 'relaxing', 'romance', 'santa', 'serene', 'shamrock', 'soothing', 'spacey', 'sports', 'spring', 'stardust', 'thanksgiving', 'tranquil', 'warming', 'zombie'] | None=None, power_on: bool=True):
        """

        Args:
            entity_id: Entity ID
            palette:  Example: ['[[0, 100, 100, 3500], [60, 100, 100, 3500]]']"""
        ...

    @staticmethod
    def effect_move(*, entity_id: str, speed: int=3.0, direction: Literal['', 'right', 'left']='right', theme: Literal['', 'autumn', 'blissful', 'bias_lighting', 'calaveras', 'cheerful', 'christmas', 'dream', 'energizing', 'epic', 'evening', 'exciting', 'fantasy', 'focusing', 'gentle', 'halloween', 'hanukkah', 'holly', 'hygge', 'independence', 'intense', 'love', 'kwanzaa', 'mellow', 'party', 'peaceful', 'powerful', 'proud', 'pumpkin', 'relaxing', 'romance', 'santa', 'serene', 'shamrock', 'soothing', 'spacey', 'sports', 'spring', 'stardust', 'thanksgiving', 'tranquil', 'warming', 'zombie']='exciting', power_on: bool=True):
        """

        Args:
            entity_id: Entity ID
            speed:  Example: 3.0
            direction:  Example: right
            theme:  Example: exciting"""
        ...

    @staticmethod
    def effect_pulse(*, entity_id: str, mode: Literal['', 'blink', 'breathe', 'ping', 'strobe', 'solid'] | None=None, brightness: int | None=None, brightness_pct: int | None=None, color_name: str | None=None, rgb_color: Any | None=None, period: int=1.0, cycles: int=1, power_on: bool=True):
        """

        Args:
            entity_id: Entity ID
            color_name:  Example: red
            rgb_color:  Example: [255, 100, 100]"""
        ...

    @staticmethod
    def effect_sky(*, entity_id: str, power_on: bool=True, speed: int=50, sky_type: Literal['', 'Clouds', 'Sunrise', 'Sunset']='Clouds', cloud_saturation_min: int=50, cloud_saturation_max: int=180, palette: Any | None=None):
        """

        Args:
            entity_id: Entity ID
            speed:  Example: 50
            sky_type:  Example: Clouds
            cloud_saturation_min:  Example: 50
            cloud_saturation_max:  Example: 180
            palette:  Example: ['[200, 1, 1, 3500]', '[241, 1, 0.01, 3500]', '[189, 1, 0.08, 3500]', '[40, 1, 1, 3500]', '[40, 0.5, 1, 3500]', '[40, 0, 1, 6500]']"""
        ...

    @staticmethod
    def effect_stop(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def paint_theme(*, entity_id: str, palette: Any | None=None, theme: Literal['', 'autumn', 'blissful', 'bias_lighting', 'calaveras', 'cheerful', 'christmas', 'dream', 'energizing', 'epic', 'evening', 'exciting', 'fantasy', 'focusing', 'gentle', 'halloween', 'hanukkah', 'holly', 'hygge', 'independence', 'intense', 'love', 'kwanzaa', 'mellow', 'party', 'peaceful', 'powerful', 'proud', 'pumpkin', 'relaxing', 'romance', 'santa', 'serene', 'shamrock', 'soothing', 'spacey', 'sports', 'spring', 'stardust', 'thanksgiving', 'tranquil', 'warming', 'zombie']='exciting', transition: int | None=None, power_on: bool=True):
        """

        Args:
            entity_id: Entity ID
            palette:  Example: ['[[0, 100, 100, 3500], [60, 100, 100, 3500]]']
            theme:  Example: exciting"""
        ...

    @staticmethod
    def set_state(*, entity_id: str, infrared: int | None=None, zones: Any | None=None, transition: int | None=None, power: bool | None=None):
        """

        Args:
            entity_id: Entity ID
            zones:  Example: [0,5]"""
        ...

    @staticmethod
    def set_hev_cycle_state(*, entity_id: str, power: bool, duration: int=7200):
        """

        Args:
            entity_id: Entity ID
            power:  Example: True
            duration:  Example: 3600"""
        ...

class _light_state(StateVal):
    brightness: int
    color_mode: str
    color_temp: Any
    color_temp_kelvin: Any
    effect: Any
    effect_list: list
    hs_color: tuple
    max_color_temp_kelvin: int
    max_mireds: int
    min_color_temp_kelvin: int
    min_mireds: int
    rgb_color: tuple
    supported_color_modes: list
    supported_features: int
    xy_color: tuple

    def turn_on(self, *, transition: int | None=None, rgb_color: tuple[int, int, int] | None=None, color_temp_kelvin: int | None=None, brightness_pct: int | None=None, brightness_step_pct: int | None=None, effect: str | None=None, rgbw_color: Any | None=None, rgbww_color: Any | None=None, color_name: Literal['', 'homeassistant', 'aliceblue', 'antiquewhite', 'aqua', 'aquamarine', 'azure', 'beige', 'bisque', 'blanchedalmond', 'blue', 'blueviolet', 'brown', 'burlywood', 'cadetblue', 'chartreuse', 'chocolate', 'coral', 'cornflowerblue', 'cornsilk', 'crimson', 'cyan', 'darkblue', 'darkcyan', 'darkgoldenrod', 'darkgray', 'darkgreen', 'darkgrey', 'darkkhaki', 'darkmagenta', 'darkolivegreen', 'darkorange', 'darkorchid', 'darkred', 'darksalmon', 'darkseagreen', 'darkslateblue', 'darkslategray', 'darkslategrey', 'darkturquoise', 'darkviolet', 'deeppink', 'deepskyblue', 'dimgray', 'dimgrey', 'dodgerblue', 'firebrick', 'floralwhite', 'forestgreen', 'fuchsia', 'gainsboro', 'ghostwhite', 'gold', 'goldenrod', 'gray', 'green', 'greenyellow', 'grey', 'honeydew', 'hotpink', 'indianred', 'indigo', 'ivory', 'khaki', 'lavender', 'lavenderblush', 'lawngreen', 'lemonchiffon', 'lightblue', 'lightcoral', 'lightcyan', 'lightgoldenrodyellow', 'lightgray', 'lightgreen', 'lightgrey', 'lightpink', 'lightsalmon', 'lightseagreen', 'lightskyblue', 'lightslategray', 'lightslategrey', 'lightsteelblue', 'lightyellow', 'lime', 'limegreen', 'linen', 'magenta', 'maroon', 'mediumaquamarine', 'mediumblue', 'mediumorchid', 'mediumpurple', 'mediumseagreen', 'mediumslateblue', 'mediumspringgreen', 'mediumturquoise', 'mediumvioletred', 'midnightblue', 'mintcream', 'mistyrose', 'moccasin', 'navajowhite', 'navy', 'navyblue', 'oldlace', 'olive', 'olivedrab', 'orange', 'orangered', 'orchid', 'palegoldenrod', 'palegreen', 'paleturquoise', 'palevioletred', 'papayawhip', 'peachpuff', 'peru', 'pink', 'plum', 'powderblue', 'purple', 'red', 'rosybrown', 'royalblue', 'saddlebrown', 'salmon', 'sandybrown', 'seagreen', 'seashell', 'sienna', 'silver', 'skyblue', 'slateblue', 'slategray', 'slategrey', 'snow', 'springgreen', 'steelblue', 'tan', 'teal', 'thistle', 'tomato', 'turquoise', 'violet', 'wheat', 'white', 'whitesmoke', 'yellow', 'yellowgreen'] | None=None, hs_color: Any | None=None, xy_color: Any | None=None, color_temp: int | None=None, brightness: int | None=None, brightness_step: int | None=None, white=None, profile: str | None=None, flash: Literal['', 'long', 'short'] | None=None):
        """

        Args:
            rgb_color:  Example: [255, 100, 100]
            rgbw_color:  Example: [255, 100, 100, 50]
            rgbww_color:  Example: [255, 100, 100, 50, 70]
            hs_color:  Example: [300, 70]
            xy_color:  Example: [0.52, 0.43]
            profile:  Example: relax"""
        ...

    def turn_off(self, *, transition: int | None=None, flash: Literal['', 'long', 'short'] | None=None):
        ...

    def toggle(self, *, transition: int | None=None, rgb_color: tuple[int, int, int] | None=None, color_temp_kelvin: int | None=None, brightness_pct: int | None=None, effect: str | None=None, rgbw_color: Any | None=None, rgbww_color: Any | None=None, color_name: Literal['', 'homeassistant', 'aliceblue', 'antiquewhite', 'aqua', 'aquamarine', 'azure', 'beige', 'bisque', 'blanchedalmond', 'blue', 'blueviolet', 'brown', 'burlywood', 'cadetblue', 'chartreuse', 'chocolate', 'coral', 'cornflowerblue', 'cornsilk', 'crimson', 'cyan', 'darkblue', 'darkcyan', 'darkgoldenrod', 'darkgray', 'darkgreen', 'darkgrey', 'darkkhaki', 'darkmagenta', 'darkolivegreen', 'darkorange', 'darkorchid', 'darkred', 'darksalmon', 'darkseagreen', 'darkslateblue', 'darkslategray', 'darkslategrey', 'darkturquoise', 'darkviolet', 'deeppink', 'deepskyblue', 'dimgray', 'dimgrey', 'dodgerblue', 'firebrick', 'floralwhite', 'forestgreen', 'fuchsia', 'gainsboro', 'ghostwhite', 'gold', 'goldenrod', 'gray', 'green', 'greenyellow', 'grey', 'honeydew', 'hotpink', 'indianred', 'indigo', 'ivory', 'khaki', 'lavender', 'lavenderblush', 'lawngreen', 'lemonchiffon', 'lightblue', 'lightcoral', 'lightcyan', 'lightgoldenrodyellow', 'lightgray', 'lightgreen', 'lightgrey', 'lightpink', 'lightsalmon', 'lightseagreen', 'lightskyblue', 'lightslategray', 'lightslategrey', 'lightsteelblue', 'lightyellow', 'lime', 'limegreen', 'linen', 'magenta', 'maroon', 'mediumaquamarine', 'mediumblue', 'mediumorchid', 'mediumpurple', 'mediumseagreen', 'mediumslateblue', 'mediumspringgreen', 'mediumturquoise', 'mediumvioletred', 'midnightblue', 'mintcream', 'mistyrose', 'moccasin', 'navajowhite', 'navy', 'navyblue', 'oldlace', 'olive', 'olivedrab', 'orange', 'orangered', 'orchid', 'palegoldenrod', 'palegreen', 'paleturquoise', 'palevioletred', 'papayawhip', 'peachpuff', 'peru', 'pink', 'plum', 'powderblue', 'purple', 'red', 'rosybrown', 'royalblue', 'saddlebrown', 'salmon', 'sandybrown', 'seagreen', 'seashell', 'sienna', 'silver', 'skyblue', 'slateblue', 'slategray', 'slategrey', 'snow', 'springgreen', 'steelblue', 'tan', 'teal', 'thistle', 'tomato', 'turquoise', 'violet', 'wheat', 'white', 'whitesmoke', 'yellow', 'yellowgreen'] | None=None, hs_color: Any | None=None, xy_color: Any | None=None, color_temp: int | None=None, brightness: int | None=None, white=None, profile: str | None=None, flash: Literal['', 'long', 'short'] | None=None):
        """

        Args:
            rgb_color:  Example: [255, 100, 100]
            rgbw_color:  Example: [255, 100, 100, 50]
            rgbww_color:  Example: [255, 100, 100, 50, 70]
            hs_color:  Example: [300, 70]
            xy_color:  Example: [0.52, 0.43]
            profile:  Example: relax"""
        ...

class light:
    office_light_1: _light_state
    office_2: _light_state
    stairs_r: _light_state
    stairs_left: _light_state
    stairs: _light_state
    julias_desk_light: _light_state
    hall_light: _light_state
    battery_soc_lamp: _light_state
    front_porch_candle: _light_state
    david: _light_state

    @staticmethod
    def turn_on(*, entity_id: str, transition: int | None=None, rgb_color: tuple[int, int, int] | None=None, color_temp_kelvin: int | None=None, brightness_pct: int | None=None, brightness_step_pct: int | None=None, effect: str | None=None, rgbw_color: Any | None=None, rgbww_color: Any | None=None, color_name: Literal['', 'homeassistant', 'aliceblue', 'antiquewhite', 'aqua', 'aquamarine', 'azure', 'beige', 'bisque', 'blanchedalmond', 'blue', 'blueviolet', 'brown', 'burlywood', 'cadetblue', 'chartreuse', 'chocolate', 'coral', 'cornflowerblue', 'cornsilk', 'crimson', 'cyan', 'darkblue', 'darkcyan', 'darkgoldenrod', 'darkgray', 'darkgreen', 'darkgrey', 'darkkhaki', 'darkmagenta', 'darkolivegreen', 'darkorange', 'darkorchid', 'darkred', 'darksalmon', 'darkseagreen', 'darkslateblue', 'darkslategray', 'darkslategrey', 'darkturquoise', 'darkviolet', 'deeppink', 'deepskyblue', 'dimgray', 'dimgrey', 'dodgerblue', 'firebrick', 'floralwhite', 'forestgreen', 'fuchsia', 'gainsboro', 'ghostwhite', 'gold', 'goldenrod', 'gray', 'green', 'greenyellow', 'grey', 'honeydew', 'hotpink', 'indianred', 'indigo', 'ivory', 'khaki', 'lavender', 'lavenderblush', 'lawngreen', 'lemonchiffon', 'lightblue', 'lightcoral', 'lightcyan', 'lightgoldenrodyellow', 'lightgray', 'lightgreen', 'lightgrey', 'lightpink', 'lightsalmon', 'lightseagreen', 'lightskyblue', 'lightslategray', 'lightslategrey', 'lightsteelblue', 'lightyellow', 'lime', 'limegreen', 'linen', 'magenta', 'maroon', 'mediumaquamarine', 'mediumblue', 'mediumorchid', 'mediumpurple', 'mediumseagreen', 'mediumslateblue', 'mediumspringgreen', 'mediumturquoise', 'mediumvioletred', 'midnightblue', 'mintcream', 'mistyrose', 'moccasin', 'navajowhite', 'navy', 'navyblue', 'oldlace', 'olive', 'olivedrab', 'orange', 'orangered', 'orchid', 'palegoldenrod', 'palegreen', 'paleturquoise', 'palevioletred', 'papayawhip', 'peachpuff', 'peru', 'pink', 'plum', 'powderblue', 'purple', 'red', 'rosybrown', 'royalblue', 'saddlebrown', 'salmon', 'sandybrown', 'seagreen', 'seashell', 'sienna', 'silver', 'skyblue', 'slateblue', 'slategray', 'slategrey', 'snow', 'springgreen', 'steelblue', 'tan', 'teal', 'thistle', 'tomato', 'turquoise', 'violet', 'wheat', 'white', 'whitesmoke', 'yellow', 'yellowgreen'] | None=None, hs_color: Any | None=None, xy_color: Any | None=None, color_temp: int | None=None, brightness: int | None=None, brightness_step: int | None=None, white=None, profile: str | None=None, flash: Literal['', 'long', 'short'] | None=None):
        """

        Args:
            entity_id: Entity ID
            rgb_color:  Example: [255, 100, 100]
            rgbw_color:  Example: [255, 100, 100, 50]
            rgbww_color:  Example: [255, 100, 100, 50, 70]
            hs_color:  Example: [300, 70]
            xy_color:  Example: [0.52, 0.43]
            profile:  Example: relax"""
        ...

    @staticmethod
    def turn_off(*, entity_id: str, transition: int | None=None, flash: Literal['', 'long', 'short'] | None=None):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle(*, entity_id: str, transition: int | None=None, rgb_color: tuple[int, int, int] | None=None, color_temp_kelvin: int | None=None, brightness_pct: int | None=None, effect: str | None=None, rgbw_color: Any | None=None, rgbww_color: Any | None=None, color_name: Literal['', 'homeassistant', 'aliceblue', 'antiquewhite', 'aqua', 'aquamarine', 'azure', 'beige', 'bisque', 'blanchedalmond', 'blue', 'blueviolet', 'brown', 'burlywood', 'cadetblue', 'chartreuse', 'chocolate', 'coral', 'cornflowerblue', 'cornsilk', 'crimson', 'cyan', 'darkblue', 'darkcyan', 'darkgoldenrod', 'darkgray', 'darkgreen', 'darkgrey', 'darkkhaki', 'darkmagenta', 'darkolivegreen', 'darkorange', 'darkorchid', 'darkred', 'darksalmon', 'darkseagreen', 'darkslateblue', 'darkslategray', 'darkslategrey', 'darkturquoise', 'darkviolet', 'deeppink', 'deepskyblue', 'dimgray', 'dimgrey', 'dodgerblue', 'firebrick', 'floralwhite', 'forestgreen', 'fuchsia', 'gainsboro', 'ghostwhite', 'gold', 'goldenrod', 'gray', 'green', 'greenyellow', 'grey', 'honeydew', 'hotpink', 'indianred', 'indigo', 'ivory', 'khaki', 'lavender', 'lavenderblush', 'lawngreen', 'lemonchiffon', 'lightblue', 'lightcoral', 'lightcyan', 'lightgoldenrodyellow', 'lightgray', 'lightgreen', 'lightgrey', 'lightpink', 'lightsalmon', 'lightseagreen', 'lightskyblue', 'lightslategray', 'lightslategrey', 'lightsteelblue', 'lightyellow', 'lime', 'limegreen', 'linen', 'magenta', 'maroon', 'mediumaquamarine', 'mediumblue', 'mediumorchid', 'mediumpurple', 'mediumseagreen', 'mediumslateblue', 'mediumspringgreen', 'mediumturquoise', 'mediumvioletred', 'midnightblue', 'mintcream', 'mistyrose', 'moccasin', 'navajowhite', 'navy', 'navyblue', 'oldlace', 'olive', 'olivedrab', 'orange', 'orangered', 'orchid', 'palegoldenrod', 'palegreen', 'paleturquoise', 'palevioletred', 'papayawhip', 'peachpuff', 'peru', 'pink', 'plum', 'powderblue', 'purple', 'red', 'rosybrown', 'royalblue', 'saddlebrown', 'salmon', 'sandybrown', 'seagreen', 'seashell', 'sienna', 'silver', 'skyblue', 'slateblue', 'slategray', 'slategrey', 'snow', 'springgreen', 'steelblue', 'tan', 'teal', 'thistle', 'tomato', 'turquoise', 'violet', 'wheat', 'white', 'whitesmoke', 'yellow', 'yellowgreen'] | None=None, hs_color: Any | None=None, xy_color: Any | None=None, color_temp: int | None=None, brightness: int | None=None, white=None, profile: str | None=None, flash: Literal['', 'long', 'short'] | None=None):
        """

        Args:
            entity_id: Entity ID
            rgb_color:  Example: [255, 100, 100]
            rgbw_color:  Example: [255, 100, 100, 50]
            rgbww_color:  Example: [255, 100, 100, 50, 70]
            hs_color:  Example: [300, 70]
            xy_color:  Example: [0.52, 0.43]
            profile:  Example: relax"""
        ...

class _lock_state(StateVal):
    supported_features: int

    def unlock(self, code: str | None):
        """

        Args:
            code:  Example: 1234"""
        ...

    def lock(self, code: str | None):
        """

        Args:
            code:  Example: 1234"""
        ...

    def open(self, code: str | None):
        """

        Args:
            code:  Example: 1234"""
        ...

class lock:
    yale_assure_2_lock_sl_keyed_keypad: _lock_state

    @staticmethod
    def unlock(*, entity_id: str, code: str | None=None):
        """

        Args:
            entity_id: Entity ID
            code:  Example: 1234"""
        ...

    @staticmethod
    def lock(*, entity_id: str, code: str | None=None):
        """

        Args:
            entity_id: Entity ID
            code:  Example: 1234"""
        ...

    @staticmethod
    def open(*, entity_id: str, code: str | None=None):
        """

        Args:
            entity_id: Entity ID
            code:  Example: 1234"""
        ...

class logbook:

    @staticmethod
    def log(*, name: str, message: str, entity_id: str | None=None, domain: str | None=None):
        """

        Args:
            name:  Example: Kitchen
            message:  Example: is being used
            domain:  Example: light"""
        ...

class logger:

    @staticmethod
    def set_default_level(*, level: Literal['', 'debug', 'info', 'warning', 'error', 'fatal', 'critical'] | None=None):
        ...

    @staticmethod
    def set_level():
        ...

class matter:

    @staticmethod
    def water_heater_boost(*, entity_id: str, duration: float=3600, emergency_boost: bool=False, temporary_setpoint: int=65):
        """

        Args:
            entity_id: Entity ID"""
        ...

class _media_player_state(StateVal):
    app_id: str
    app_name: str
    assumed_state: bool
    entity_picture: str
    media_album_name: str
    media_artist: str
    media_content_type: str
    media_position: int
    media_position_updated_at: datetime
    media_title: str
    restored: bool
    source: str
    source_list: list
    supported_features: int
    volume_level: float

    def turn_on(self):
        ...

    def turn_off(self):
        ...

    def toggle(self):
        ...

    def volume_up(self):
        ...

    def volume_down(self):
        ...

    def media_play_pause(self):
        ...

    def media_play(self):
        ...

    def media_pause(self):
        ...

    def media_stop(self):
        ...

    def media_next_track(self):
        ...

    def media_previous_track(self):
        ...

    def clear_playlist(self):
        ...

    def volume_set(self, volume_level: int):
        ...

    def volume_mute(self, is_volume_muted: bool):
        ...

    def media_seek(self, seek_position: float):
        ...

    def join(self, group_members: str):
        """

        Args:
            group_members:  Example: - media_player.multiroom_player2
                - media_player.multiroom_player3
                """
        ...

    def select_source(self, source: str):
        """

        Args:
            source:  Example: video1"""
        ...

    def select_sound_mode(self, sound_mode: str | None):
        """

        Args:
            sound_mode:  Example: Music"""
        ...

    def play_media(self, *, media, enqueue: Literal['', 'play', 'next', 'add', 'replace'] | None=None, announce: bool | None=None):
        """

        Args:
            media:  Example: {"media_content_id": "https://home-assistant.io/images/cast/splash.png", "media_content_type": "music"}
            announce:  Example: true"""
        ...

    def browse_media(self, *, media_content_type: str | None=None, media_content_id: str | None=None) -> dict[str, Any]:
        """

        Args:
            media_content_type:  Example: music
            media_content_id:  Example: A:ALBUMARTIST/Beatles"""
        ...

    def search_media(self, *, search_query: str, media_content_type: str | None=None, media_content_id: str | None=None, media_filter_classes: str | None=None) -> dict[str, Any]:
        """

        Args:
            search_query:  Example: Beatles
            media_content_type:  Example: music
            media_content_id:  Example: A:ALBUMARTIST/Beatles
            media_filter_classes:  Example: ['album', 'artist']"""
        ...

    def shuffle_set(self, shuffle: bool):
        ...

    def unjoin(self):
        ...

    def repeat_set(self, repeat: Literal['', 'off', 'all', 'one']):
        ...

class media_player:
    kitchen: _media_player_state
    office: _media_player_state
    lg_webos_tv_oled65b6p: _media_player_state
    roku_streambar: _media_player_state
    lg_webos_tv_cf7f: _media_player_state

    @staticmethod
    def turn_on(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_off(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def volume_up(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def volume_down(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def media_play_pause(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def media_play(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def media_pause(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def media_stop(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def media_next_track(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def media_previous_track(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def clear_playlist(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def volume_set(*, entity_id: str, volume_level: int):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def volume_mute(*, entity_id: str, is_volume_muted: bool):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def media_seek(*, entity_id: str, seek_position: float):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def join(*, entity_id: str, group_members: str):
        """

        Args:
            entity_id: Entity ID
            group_members:  Example: - media_player.multiroom_player2
                - media_player.multiroom_player3
                """
        ...

    @staticmethod
    def select_source(*, entity_id: str, source: str):
        """

        Args:
            entity_id: Entity ID
            source:  Example: video1"""
        ...

    @staticmethod
    def select_sound_mode(*, entity_id: str, sound_mode: str | None=None):
        """

        Args:
            entity_id: Entity ID
            sound_mode:  Example: Music"""
        ...

    @staticmethod
    def play_media(*, entity_id: str, media, enqueue: Literal['', 'play', 'next', 'add', 'replace'] | None=None, announce: bool | None=None):
        """

        Args:
            entity_id: Entity ID
            media:  Example: {"media_content_id": "https://home-assistant.io/images/cast/splash.png", "media_content_type": "music"}
            announce:  Example: true"""
        ...

    @staticmethod
    def browse_media(*, entity_id: str, media_content_type: str | None=None, media_content_id: str | None=None) -> dict[str, Any]:
        """

        Args:
            entity_id: Entity ID
            media_content_type:  Example: music
            media_content_id:  Example: A:ALBUMARTIST/Beatles"""
        ...

    @staticmethod
    def search_media(*, entity_id: str, search_query: str, media_content_type: str | None=None, media_content_id: str | None=None, media_filter_classes: str | None=None) -> dict[str, Any]:
        """

        Args:
            entity_id: Entity ID
            search_query:  Example: Beatles
            media_content_type:  Example: music
            media_content_id:  Example: A:ALBUMARTIST/Beatles
            media_filter_classes:  Example: ['album', 'artist']"""
        ...

    @staticmethod
    def shuffle_set(*, entity_id: str, shuffle: bool):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def unjoin(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def repeat_set(*, entity_id: str, repeat: Literal['', 'off', 'all', 'one']):
        """

        Args:
            entity_id: Entity ID"""
        ...

class mqtt:

    @staticmethod
    def publish(*, topic: str, payload=None, evaluate_payload: bool=False, qos: Literal['', '0', '1', '2']=0, retain: bool=False):
        """

        Args:
            topic:  Example: /homeassistant/hello
            payload:  Example: The temperature is {{ states('sensor.temperature') }}"""
        ...

    @staticmethod
    def dump(*, topic: str | None=None, duration: int=5):
        """

        Args:
            topic:  Example: OpenZWave/#"""
        ...

    @staticmethod
    def reload():
        ...

class notify:

    @staticmethod
    def send_message(*, entity_id: str, message: str, title: str | None=None):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def persistent_notification(*, message: str, title: str | None=None, data: Any | None=None):
        """

        Args:
            message:  Example: The garage door has been open for 10 minutes.
            title:  Example: Your Garage Door Friend
            data:  Example: platform specific"""
        ...

    @staticmethod
    def all_david(*, message: str, title: str | None=None, target: Any | None=None, data: Any | None=None):
        """Sends a notification message using the all_david service.

        Args:
            message:  Example: The garage door has been open for 10 minutes.
            title:  Example: Your Garage Door Friend
            target:  Example: platform specific
            data:  Example: platform specific"""
        ...

    @staticmethod
    def mobile_app_julia_s_iphone_2(*, message: str, title: str | None=None, target: Any | None=None, data: Any | None=None):
        """Sends a notification message using the mobile_app_julia_s_iphone_2 integration.

        Args:
            message:  Example: The garage door has been open for 10 minutes.
            title:  Example: Your Garage Door Friend
            target:  Example: platform specific
            data:  Example: platform specific"""
        ...

    @staticmethod
    def mobile_app_davids_iphone_11(*, message: str, title: str | None=None, target: Any | None=None, data: Any | None=None):
        """Sends a notification message using the mobile_app_davids_iphone_11 integration.

        Args:
            message:  Example: The garage door has been open for 10 minutes.
            title:  Example: Your Garage Door Friend
            target:  Example: platform specific
            data:  Example: platform specific"""
        ...

    @staticmethod
    def mobile_app_ipad_9(*, message: str, title: str | None=None, target: Any | None=None, data: Any | None=None):
        """Sends a notification message using the mobile_app_ipad_9 integration.

        Args:
            message:  Example: The garage door has been open for 10 minutes.
            title:  Example: Your Garage Door Friend
            target:  Example: platform specific
            data:  Example: platform specific"""
        ...

    @staticmethod
    def notify(*, message: str, title: str | None=None, target: Any | None=None, data: Any | None=None):
        """Sends a notification message using the notify service.

        Args:
            message:  Example: The garage door has been open for 10 minutes.
            title:  Example: Your Garage Door Friend
            target:  Example: platform specific
            data:  Example: platform specific"""
        ...

    @staticmethod
    def lg_webos_tv_oled65b6p(*, message: str, title: str | None=None, target: Any | None=None, data: Any | None=None):
        """Sends a notification message using the lg_webos_tv_oled65b6p service.

        Args:
            message:  Example: The garage door has been open for 10 minutes.
            title:  Example: Your Garage Door Friend
            target:  Example: platform specific
            data:  Example: platform specific"""
        ...

class _number_state(StateVal):
    attribution: str
    max: int | float
    min: int | float
    mode: str
    step: int | float
    unit_of_measurement: str

    def set_value(self, value: str):
        """

        Args:
            value:  Example: 42"""
        ...

class number:
    tailwind_iq3_status_led_brightness: _number_state
    my_home_backup_reserve: _number_state
    garage_motion_motion_timeout: _number_state
    outside_temperature_calibration: _number_state
    outside_humidity_calibration: _number_state
    garage_c3_1_led_intensity: _number_state
    motion_sensor_plus_eec694_autocalibrate_seconds: _number_state
    motion_sensor_plus_ee1700_autocalibrate_seconds: _number_state
    motion_sensor_plus_f974bc_autocalibrate_seconds: _number_state
    motion_sensor_plus_f9747c_autocalibrate_seconds: _number_state
    motion_sensor_plus_f9747c_timeout: _number_state
    motion_sensor_plus_f9747c_max_move_distance_gate: _number_state
    motion_sensor_plus_f9747c_max_still_distance_gate: _number_state
    motion_sensor_plus_f9747c_light_threshold: _number_state
    motion_sensor_plus_f9747c_g0_move_threshold: _number_state
    motion_sensor_plus_f9747c_g0_still_threshold: _number_state
    motion_sensor_plus_f9747c_g1_move_threshold: _number_state
    motion_sensor_plus_f9747c_g1_still_threshold: _number_state
    motion_sensor_plus_f9747c_g2_move_threshold: _number_state
    motion_sensor_plus_f9747c_g2_still_threshold: _number_state
    motion_sensor_plus_f9747c_g3_move_threshold: _number_state
    motion_sensor_plus_f9747c_g3_still_threshold: _number_state
    motion_sensor_plus_f9747c_g4_move_threshold: _number_state
    motion_sensor_plus_f9747c_g4_still_threshold: _number_state
    motion_sensor_plus_f9747c_g5_move_threshold: _number_state
    motion_sensor_plus_f9747c_g5_still_threshold: _number_state
    motion_sensor_plus_f9747c_g6_move_threshold: _number_state
    motion_sensor_plus_f9747c_g6_still_threshold: _number_state
    motion_sensor_plus_f9747c_g7_move_threshold: _number_state
    motion_sensor_plus_f9747c_g7_still_threshold: _number_state
    motion_sensor_plus_f9747c_g8_move_threshold: _number_state
    motion_sensor_plus_f9747c_g8_still_threshold: _number_state
    front_door_volume: _number_state
    front_door_motion_motion_timeout: _number_state
    stairs_motion_motion_timeout: _number_state
    julia_office_presense_occupancy_timeout: _number_state

    @staticmethod
    def set_value(*, entity_id: str, value: str):
        """

        Args:
            entity_id: Entity ID
            value:  Example: 42"""
        ...

class nws:

    @staticmethod
    def get_forecasts_extra(*, entity_id: str, type: Literal['', 'hourly', 'twice_daily']) -> dict[str, Any]:
        """

        Args:
            entity_id: Entity ID"""
        ...

class onedrive:

    @staticmethod
    def upload(*, config_entry_id: str, destination_folder: str, filename: Any | None=None) -> dict[str, Any]:
        ...

class persistent_notification:

    @staticmethod
    def create(*, message: str, title: str | None=None, notification_id: str | None=None):
        """

        Args:
            message:  Example: Please check your configuration.yaml.
            title:  Example: Test notification
            notification_id:  Example: 1234"""
        ...

    @staticmethod
    def dismiss(*, notification_id: str):
        """

        Args:
            notification_id:  Example: 1234"""
        ...

    @staticmethod
    def dismiss_all():
        ...

class _person_state(StateVal):
    device_trackers: list
    editable: bool
    gps_accuracy: int
    id: str
    latitude: float
    longitude: float
    source: str
    user_id: str

class person:
    david_walker: _person_state
    julia: _person_state
    mqtt_user: _person_state

    @staticmethod
    def reload():
        ...

class pyscript:

    @staticmethod
    def hello_world(*, action=None, id=None):
        """hello_world example using pyscript.

        Args:
            action: argument action
            id: argument id"""
        ...

    @staticmethod
    def reload(*, global_ctx: str | None=None):
        """Reloads all available pyscripts and restart triggers

        Args:
            global_ctx: Only reload this specific global context (file or app) Example: file.example"""
        ...

    @staticmethod
    def generate_stubs() -> dict[str, Any]:
        """Build a stub files combining builtin helpers with discovered entities and services."""
        ...

    @staticmethod
    def jupyter_kernel_start(*, key: str, kernel_name: str='pyscript', shell_port: int | None=None, iopub_port: int | None=None, stdin_port: int | None=None, control_port: int | None=None, hb_port: int | None=None, ip: str='127.0.0.1', transport: Literal['', 'tcp', 'udp']='tcp', signature_scheme: Literal['', 'hmac-sha256']='hmac-sha256'):
        """Starts a jupyter kernel for interactive use; Called by Jupyter front end and should generally not be used by users

        Args:
            key: Used for signing Example: 012345678-9abcdef023456789abcdef
            kernel_name: Kernel name Example: pyscript
            shell_port: Shell port number Example: 63599
            iopub_port: IOPub port number Example: 63598
            stdin_port: Stdin port number Example: 63597
            control_port: Control port number Example: 63596
            hb_port: Heartbeat port number Example: 63595
            ip: IP address to connect to Jupyter front end Example: 127.0.0.1
            transport: Transport type Example: tcp
            signature_scheme: Signing algorithm Example: hmac-sha256"""
        ...

class rachio:

    @staticmethod
    def stop_watering(*, devices: str | None=None):
        """

        Args:
            devices:  Example: Main House"""
        ...

    @staticmethod
    def pause_watering(*, devices: str | None=None, duration: int=60):
        """

        Args:
            devices:  Example: Main House"""
        ...

    @staticmethod
    def resume_watering(*, devices: str | None=None):
        """

        Args:
            devices:  Example: Main House"""
        ...

    @staticmethod
    def start_watering(*, entity_id: str, duration: Any | None=None):
        """

        Args:
            entity_id: Entity ID
            duration:  Example: 15"""
        ...

    @staticmethod
    def start_multiple_zone_schedule(*, entity_id: str, duration: Any):
        """

        Args:
            entity_id: Entity ID
            duration:  Example: 15, 20"""
        ...

class recorder:

    @staticmethod
    def purge(*, keep_days: int | None=None, repack: bool=False, apply_filter: bool=False):
        ...

    @staticmethod
    def purge_entities(*, entity_id: str | None=None, domains: Any | None=None, entity_globs: Any | None=None, keep_days: int=0):
        """

        Args:
            domains:  Example: sun
            entity_globs:  Example: domain*.object_id*"""
        ...

    @staticmethod
    def enable():
        ...

    @staticmethod
    def disable():
        ...

    @staticmethod
    def get_statistics(*, start_time: datetime, statistic_ids, period: Literal['', '5minute', 'hour', 'day', 'week', 'month'], types: Literal['', 'change', 'last_reset', 'max', 'mean', 'min', 'state', 'sum'], end_time: datetime | None=None, units: Any | None=None) -> dict[str, Any]:
        """

        Args:
            start_time:  Example: 2025-01-01 00:00:00
            statistic_ids:  Example: ['sensor.energy_consumption', 'sensor.temperature']
            period:  Example: hour
            types:  Example: ['mean', 'sum']
            end_time:  Example: 2025-01-02 00:00:00
            units:  Example: {'energy': 'kWh', 'temperature': '°C'}"""
        ...

class _remote_state(StateVal):
    supported_features: int

    def turn_off(self):
        ...

    def turn_on(self, activity: str | None):
        """

        Args:
            activity:  Example: BedroomTV"""
        ...

    def toggle(self):
        ...

    def send_command(self, *, command: Any, device: str | None=None, num_repeats: int=1, delay_secs: int=0.4, hold_secs: int=0):
        """

        Args:
            command:  Example: Play
            device:  Example: 32756745"""
        ...

    def learn_command(self, *, device: str | None=None, command: Any | None=None, command_type: Literal['', 'ir', 'rf']='ir', alternative: bool | None=None, timeout: int | None=None):
        """

        Args:
            device:  Example: television
            command:  Example: Turn on"""
        ...

    def delete_command(self, *, command: Any, device: str | None=None):
        """

        Args:
            command:  Example: Mute
            device:  Example: television"""
        ...

class remote:
    kitchen: _remote_state
    office: _remote_state
    roku_streambar: _remote_state

    @staticmethod
    def turn_off(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_on(*, entity_id: str, activity: str | None=None):
        """

        Args:
            entity_id: Entity ID
            activity:  Example: BedroomTV"""
        ...

    @staticmethod
    def toggle(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def send_command(*, entity_id: str, command: Any, device: str | None=None, num_repeats: int=1, delay_secs: int=0.4, hold_secs: int=0):
        """

        Args:
            entity_id: Entity ID
            command:  Example: Play
            device:  Example: 32756745"""
        ...

    @staticmethod
    def learn_command(*, entity_id: str, device: str | None=None, command: Any | None=None, command_type: Literal['', 'ir', 'rf']='ir', alternative: bool | None=None, timeout: int | None=None):
        """

        Args:
            entity_id: Entity ID
            device:  Example: television
            command:  Example: Turn on"""
        ...

    @staticmethod
    def delete_command(*, entity_id: str, command: Any, device: str | None=None):
        """

        Args:
            entity_id: Entity ID
            command:  Example: Mute
            device:  Example: television"""
        ...

class resmed_myair:

    @staticmethod
    def force_poll_dbwalker0min_gmail_com():
        ...

class roku:

    @staticmethod
    def search(*, entity_id: str, keyword: str):
        """

        Args:
            entity_id: Entity ID
            keyword:  Example: Space Jam"""
        ...

class _scene_state(StateVal):
    id: str

    def delete(self):
        ...

    def turn_on(self, transition: int | None):
        ...

class scene:
    stairs_tv_on: _scene_state
    stairs_motion: _scene_state
    front_porch_light_motion: _scene_state
    bedroom_dim: _scene_state
    bedroom_dim_really: _scene_state

    @staticmethod
    def reload():
        ...

    @staticmethod
    def apply(*, entities: Any, transition: int | None=None):
        """

        Args:
            entities:  Example: light.kitchen: "on"
                light.ceiling:
                  state: "on"
                  brightness: 80
                """
        ...

    @staticmethod
    def create(*, scene_id: str, entities: Any | None=None, snapshot_entities: str | None=None):
        """

        Args:
            scene_id:  Example: all_lights
            entities:  Example: light.tv_back_light: "on"
                light.ceiling:
                  state: "on"
                  brightness: 200
                
            snapshot_entities:  Example: - light.ceiling
                - light.kitchen
                """
        ...

    @staticmethod
    def delete(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_on(*, entity_id: str, transition: int | None=None):
        """

        Args:
            entity_id: Entity ID"""
        ...

class schedule:

    @staticmethod
    def reload():
        ...

    @staticmethod
    def get_schedule(*, entity_id: str) -> dict[str, Any]:
        """

        Args:
            entity_id: Entity ID"""
        ...

class _script_state(StateVal):
    current: int
    last_triggered: datetime
    mode: str
    restored: bool
    supported_features: int

    def turn_on(self):
        ...

    def turn_off(self):
        ...

    def toggle(self):
        ...

class script:
    open_garage: _script_state
    autoopen_david: _script_state
    auto_open_julia: _script_state
    unlock_front_door: _script_state
    test_filelog_append: _script_state
    test_filelog_clear: _script_state
    conditional_log_event: _script_state
    junkus: _script_state
    porch_christmas: _script_state
    variables: _script_state
    office_2_dimming_loop_snzb_01p: _script_state

    @staticmethod
    def open_garage() -> dict[str, Any]:
        ...

    @staticmethod
    def autoopen_david() -> dict[str, Any]:
        ...

    @staticmethod
    def auto_open_julia() -> dict[str, Any]:
        ...

    @staticmethod
    def unlock_front_door() -> dict[str, Any]:
        ...

    @staticmethod
    def conditional_log_event(*, debug_mode: bool=False, level: Literal['', 'info', 'warning', 'error', 'success']='info', message: str | None=None) -> dict[str, Any]:
        """

        Args:
            debug_mode: Logs an event if debug mode is enabled.
                
            level: The log level for the event.
                
            message: The log message to send.
                """
        ...

    @staticmethod
    def junkus() -> dict[str, Any]:
        ...

    @staticmethod
    def porch_christmas(*, state=None) -> dict[str, Any]:
        """

        Args:
            state: on | off | motion"""
        ...

    @staticmethod
    def reload():
        ...

    @staticmethod
    def turn_on(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_off(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

class _select_state(StateVal):
    options: list

    def select_first(self):
        ...

    def select_last(self):
        ...

    def select_next(self, cycle: bool):
        ...

    def select_option(self, option: str):
        '''

        Args:
            option:  Example: "Item A"'''
        ...

    def select_previous(self, cycle: bool):
        ...

class select:
    my_home_operation_mode: _select_state
    my_home_allow_export: _select_state
    solcast_pv_forecast_use_forecast_field: _select_state
    zigbee2mqtt_bridge_log_level: _select_state
    outside_temperature_units: _select_state
    battery_soc_lamp_theme: _select_state
    front_porch_candle_theme: _select_state
    julia_office_presense_occupancy_sensitivity: _select_state
    yale_assure_2_lock_sl_keyed_keypad_current_lock_mode: _select_state
    span_panel_outlets_outdoor_by_ac_condenser_circuit_priority: _select_state
    span_panel_dryer_circuit_priority: _select_state
    span_panel_furnace_circuit_priority: _select_state
    span_panel_microwave_circuit_priority: _select_state
    span_panel_oven_circuit_priority: _select_state
    span_panel_outlets_garage_garage_door_opener_circuit_priority: _select_state
    span_panel_lights_dining_room_garage_circuit_priority: _select_state
    span_panel_lights_hallway_stair_way_circuit_priority: _select_state
    span_panel_lights_outlets_upstairs_circuit_priority: _select_state
    span_panel_tank_electric_resistance_water_heater_circuit_priority: _select_state
    span_panel_outlets_kitchen_gfci_right_side_sink_circuit_priority: _select_state
    span_panel_other_ev_charger_circuit_priority: _select_state
    span_panel_outlets_kitchen_left_side_sink_circuit_priority: _select_state
    span_panel_outlets_disposal_outlets_dishwasher_circuit_priority: _select_state
    span_panel_ac_condenser_circuit_priority: _select_state
    span_panel_outlets_dining_room_circuit_priority: _select_state
    span_panel_lights_kitchen_circuit_priority: _select_state
    span_panel_refrigerator_circuit_priority: _select_state
    span_panel_office_outlets_bedroom_hallway_entry_light_lof_circuit_priority: _select_state

    @staticmethod
    def select_first(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def select_last(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def select_next(*, entity_id: str, cycle: bool=True):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def select_option(*, entity_id: str, option: str):
        '''

        Args:
            entity_id: Entity ID
            option:  Example: "Item A"'''
        ...

    @staticmethod
    def select_previous(*, entity_id: str, cycle: bool=True):
        """

        Args:
            entity_id: Entity ID"""
        ...

class _sensor_state(StateVal):
    Available: str
    Confidence: str
    Country: str
    Locality: str
    Location: list
    Name: str
    Ocean: str
    Thoroughfare: str
    Total: str
    Types: list
    Zones: list
    amperage: str
    answered: bool
    attribution: str
    auto_update_divisions: int
    auto_update_queue: list
    azimuth: float
    capacity: int
    capacity_dc: float
    category: str
    created_at: datetime
    cycle_date: str
    dataCorrect: bool
    dayname: str
    detailedForecast: list
    detailedHourly: list
    eda7_4b34_1af3_567c: int | float | datetime
    estimate: int | float | datetime
    estimate10: int | float | datetime
    estimate10_eda7_4b34_1af3_567c: int | float | datetime
    estimate90: int | float | datetime
    estimate90_eda7_4b34_1af3_567c: int | float | datetime
    estimate_eda7_4b34_1af3_567c: int | float | datetime
    expected_total_gallons: float
    expected_total_hcf: float
    failure_count_14_day: int
    failure_count_7_day: int
    failure_count_today: int
    from_date: str
    grace_period_remaining: str
    high_usage_level: int
    html: str
    install_date: str
    ip_addresses: list
    last_attempt: datetime
    last_period: str
    last_reset: str
    last_valid_changed: str
    last_valid_state: str
    loss_factor: float
    name: str
    next_auto_update: datetime
    next_reset: str
    options: list
    querytype: str
    recording_status: str
    resolver: str
    resource_id: str
    restored: bool
    service_charge: Any
    state_class: str
    status: str
    supported_features: int
    tabs: str
    tags: list
    tilt: int
    to_date: str
    unit_of_measurement: str
    usage_date: str
    usage_gallons: float
    usage_hcf: float
    voltage: str | int

class sensor:
    sun_next_dawn: _sensor_state
    sun_next_dusk: _sensor_state
    sun_next_midnight: _sensor_state
    sun_next_noon: _sensor_state
    sun_next_rising: _sensor_state
    sun_next_setting: _sensor_state
    backup_backup_manager_state: _sensor_state
    backup_next_scheduled_automatic_backup: _sensor_state
    backup_last_successful_automatic_backup: _sensor_state
    julia_s_iphone_2_battery_level: _sensor_state
    julia_s_iphone_2_geocoded_location: _sensor_state
    julia_s_iphone_2_sim_1: _sensor_state
    julia_s_iphone_2_app_version: _sensor_state
    julia_s_iphone_2_sim_2: _sensor_state
    julia_s_iphone_2_last_update_trigger: _sensor_state
    julia_s_iphone_2_location_permission: _sensor_state
    julia_s_iphone_2_battery_state: _sensor_state
    julia_s_iphone_2_audio_output: _sensor_state
    julia_s_iphone_2_ssid: _sensor_state
    julia_s_iphone_2_storage: _sensor_state
    julia_s_iphone_2_connection_type: _sensor_state
    julia_s_iphone_2_bssid: _sensor_state
    julia_s_iphone_2_steps: _sensor_state
    julia_s_iphone_2_distance: _sensor_state
    julia_s_iphone_2_activity: _sensor_state
    julia_s_iphone_2_average_active_pace: _sensor_state
    julia_s_iphone_2_floors_descended: _sensor_state
    julia_s_iphone_2_floors_ascended: _sensor_state
    downstairs_temperature: _sensor_state
    downstairs_humidity: _sensor_state
    my_home_solar_power: _sensor_state
    my_home_percentage_charged: _sensor_state
    my_home_battery_power: _sensor_state
    my_home_load_power: _sensor_state
    my_home_grid_power: _sensor_state
    my_home_grid_status: _sensor_state
    my_home_grid_imported: _sensor_state
    my_home_home_usage: _sensor_state
    my_home_battery_charged: _sensor_state
    my_home_battery_discharged: _sensor_state
    my_home_solar_generated: _sensor_state
    my_home_grid_exported: _sensor_state
    my_home_vpp_backup_reserve: _sensor_state
    my_home_version: _sensor_state
    solcast_pv_forecast_api_used: _sensor_state
    solcast_pv_forecast_api_limit: _sensor_state
    solcast_pv_forecast_forecast_this_hour: _sensor_state
    solcast_pv_forecast_forecast_next_hour: _sensor_state
    solcast_pv_forecast_forecast_remaining_today: _sensor_state
    solcast_pv_forecast_api_last_polled: _sensor_state
    solcast_pv_forecast_peak_time_today: _sensor_state
    solcast_pv_forecast_peak_time_tomorrow: _sensor_state
    solcast_pv_forecast_peak_forecast_today: _sensor_state
    solcast_pv_forecast_peak_forecast_tomorrow: _sensor_state
    solcast_pv_forecast_power_now: _sensor_state
    solcast_pv_forecast_power_in_1_hour: _sensor_state
    solcast_pv_forecast_power_in_30_minutes: _sensor_state
    solcast_pv_forecast_forecast_today: _sensor_state
    solcast_pv_forecast_forecast_tomorrow: _sensor_state
    solcast_pv_forecast_hard_limit_set: _sensor_state
    david_walker: _sensor_state
    heat_pump_water_heater_tank_health: _sensor_state
    heat_pump_water_heater_available_hot_water: _sensor_state
    heat_pump_water_heater_compressor_health: _sensor_state
    heat_pump_water_heater_override_status: _sensor_state
    heat_pump_water_heater_water_usage_today: _sensor_state
    heat_pump_water_heater_power_usage_today: _sensor_state
    heat_pump_water_heater_alert_count: _sensor_state
    heat_pump_water_heater_running_state: _sensor_state
    zigbee2mqtt_bridge_version: _sensor_state
    davids_iphone_11_activity: _sensor_state
    davids_iphone_11_distance: _sensor_state
    davids_iphone_11_floors_ascended: _sensor_state
    davids_iphone_11_floors_descended: _sensor_state
    davids_iphone_11_steps: _sensor_state
    davids_iphone_11_average_active_pace: _sensor_state
    davids_iphone_11_battery_level: _sensor_state
    davids_iphone_11_storage: _sensor_state
    davids_iphone_11_battery_state: _sensor_state
    davids_iphone_11_ssid: _sensor_state
    davids_iphone_11_bssid: _sensor_state
    davids_iphone_11_connection_type: _sensor_state
    davids_iphone_11_sim_1: _sensor_state
    davids_iphone_11_sim_2: _sensor_state
    davids_iphone_11_last_update_trigger: _sensor_state
    davids_iphone_11_location_permission: _sensor_state
    davids_iphone_11_audio_output: _sensor_state
    davids_iphone_11_app_version: _sensor_state
    davids_iphone_11_geocoded_location: _sensor_state
    backup_last_attempted_automatic_backup: _sensor_state
    garage_motion_illumination: _sensor_state
    garage_motion_battery: _sensor_state
    garage_motion_voltage: _sensor_state
    davids_iphone_11_watch_battery_state: _sensor_state
    davids_iphone_11_watch_battery_level: _sensor_state
    onedrive_used_storage: _sensor_state
    onedrive_remaining_storage: _sensor_state
    onedrive_drive_state: _sensor_state
    outside_battery: _sensor_state
    outside_voltage: _sensor_state
    outside_temperature: _sensor_state
    outside_humidity: _sensor_state
    julia_s_iphone_2_watch_battery_level: _sensor_state
    julia_s_iphone_2_watch_battery_state: _sensor_state
    cpap_ahi_events_per_hour: _sensor_state
    cpap_usage_minutes: _sensor_state
    cpap_mask_on_off: _sensor_state
    cpap_current_data_date: _sensor_state
    cpap_mask_leak: _sensor_state
    cpap_total_myair_score: _sensor_state
    cpap_sleep_data_last_collected: _sensor_state
    cpap_usage_time: _sensor_state
    most_recent_sleep_date: _sensor_state
    ha_log_tail: _sensor_state
    blueprint_log_2: _sensor_state
    automation_log: _sensor_state
    motion_sensor_plus_eec694_firmware_version: _sensor_state
    motion_sensor_plus_eec694_auto_calibration_status: _sensor_state
    front_door_sensor_battery: _sensor_state
    front_door_sensor_voltage: _sensor_state
    random_button_battery: _sensor_state
    random_button_voltage: _sensor_state
    back_window_sensor_battery: _sensor_state
    back_window_sensor_voltage: _sensor_state
    motion_sensor_plus_ee1700_firmware_version: _sensor_state
    motion_sensor_plus_ee1700_auto_calibration_status: _sensor_state
    motion_sensor_plus_f974bc_firmware_version: _sensor_state
    motion_sensor_plus_f974bc_auto_calibration_status: _sensor_state
    motion_sensor_plus_f9747c_firmware_version: _sensor_state
    motion_sensor_plus_f9747c_auto_calibration_status: _sensor_state
    motion_sensor_plus_f9747c_moving_distance: _sensor_state
    motion_sensor_plus_f9747c_still_distance: _sensor_state
    motion_sensor_plus_f9747c_move_energy: _sensor_state
    motion_sensor_plus_f9747c_still_energy: _sensor_state
    motion_sensor_plus_f9747c_detection_distance: _sensor_state
    motion_sensor_plus_f9747c_g0_move_energy: _sensor_state
    motion_sensor_plus_f9747c_g0_still_energy: _sensor_state
    motion_sensor_plus_f9747c_g1_move_energy: _sensor_state
    motion_sensor_plus_f9747c_g1_still_energy: _sensor_state
    motion_sensor_plus_f9747c_g2_move_energy: _sensor_state
    motion_sensor_plus_f9747c_g2_still_energy: _sensor_state
    motion_sensor_plus_f9747c_g3_move_energy: _sensor_state
    motion_sensor_plus_f9747c_g3_still_energy: _sensor_state
    motion_sensor_plus_f9747c_g4_move_energy: _sensor_state
    motion_sensor_plus_f9747c_g4_still_energy: _sensor_state
    motion_sensor_plus_f9747c_g5_move_energy: _sensor_state
    motion_sensor_plus_f9747c_g5_still_energy: _sensor_state
    motion_sensor_plus_f9747c_g6_move_energy: _sensor_state
    motion_sensor_plus_f9747c_g6_still_energy: _sensor_state
    motion_sensor_plus_f9747c_g7_move_energy: _sensor_state
    motion_sensor_plus_f9747c_g7_still_energy: _sensor_state
    motion_sensor_plus_f9747c_g8_move_energy: _sensor_state
    motion_sensor_plus_f9747c_g8_still_energy: _sensor_state
    front_door_battery: _sensor_state
    front_door_last_activity: _sensor_state
    sonoff_10027bd3d2_battery: _sensor_state
    multisensor_7_node_status: _sensor_state
    multisensor_7_air_temperature: _sensor_state
    multisensor_7_illuminance: _sensor_state
    multisensor_7_humidity: _sensor_state
    multisensor_7_ultraviolet: _sensor_state
    multisensor_7_battery_level: _sensor_state
    is_uses_lifetime_sensor: _sensor_state
    ipad_9_activity: _sensor_state
    ipad_9_battery_level: _sensor_state
    ipad_9_battery_state: _sensor_state
    ipad_9_storage: _sensor_state
    ipad_9_ssid: _sensor_state
    ipad_9_bssid: _sensor_state
    ipad_9_connection_type: _sensor_state
    ipad_9_sim_1: _sensor_state
    ipad_9_last_update_trigger: _sensor_state
    ipad_9_app_version: _sensor_state
    ipad_9_location_permission: _sensor_state
    ipad_9_audio_output: _sensor_state
    ipad_9_geocoded_location: _sensor_state
    roku_streambar_active_app: _sensor_state
    roku_streambar_active_app_id: _sensor_state
    front_door_motion_illumination: _sensor_state
    front_door_motion_battery: _sensor_state
    front_door_motion_voltage: _sensor_state
    stairs_motion_illumination: _sensor_state
    stairs_motion_battery: _sensor_state
    stairs_motion_voltage: _sensor_state
    acwd_water_david_walker_current_cycle_usage: _sensor_state
    acwd_water_david_walker_current_cycle_projected: _sensor_state
    acwd_water_david_walker_last_billing_cycle: _sensor_state
    acwd_water_david_walker_average_usage: _sensor_state
    acwd_water_david_walker_highest_usage_ever: _sensor_state
    water_use: _sensor_state
    julia_office_presense_illumination: _sensor_state
    myip: _sensor_state
    my_water_meter: _sensor_state
    node_20_node_status: _sensor_state
    yale_assure_2_lock_sl_keyed_keypad_battery_level: _sensor_state
    walker5: _sensor_state
    walker_iot: _sensor_state
    u6_pro_uptime: _sensor_state
    usw_flex_mini_uptime: _sensor_state
    walker_home_uptime: _sensor_state
    usw_flex_mini_uptime_2: _sensor_state
    u6_pro_uplink_mac: _sensor_state
    usw_flex_mini_uplink_mac: _sensor_state
    usw_flex_mini_uplink_mac_2: _sensor_state
    u6_pro_state: _sensor_state
    usw_flex_mini_state: _sensor_state
    walker_home_state: _sensor_state
    usw_flex_mini_state_2: _sensor_state
    u6_pro_cpu_utilization: _sensor_state
    usw_flex_mini_cpu_utilization: _sensor_state
    walker_home_cpu_utilization: _sensor_state
    usw_flex_mini_cpu_utilization_2: _sensor_state
    u6_pro_memory_utilization: _sensor_state
    usw_flex_mini_memory_utilization: _sensor_state
    walker_home_memory_utilization: _sensor_state
    usw_flex_mini_memory_utilization_2: _sensor_state
    span_panel_dsm_state: _sensor_state
    span_panel_dsm_grid_state: _sensor_state
    span_panel_current_run_config: _sensor_state
    span_panel_main_relay_state: _sensor_state
    span_panel_current_power: _sensor_state
    span_panel_feed_through_power: _sensor_state
    span_panel_main_meter_produced_energy: _sensor_state
    span_panel_main_meter_consumed_energy: _sensor_state
    span_panel_feed_through_produced_energy: _sensor_state
    span_panel_feed_through_consumed_energy: _sensor_state
    span_panel_main_meter_net_energy: _sensor_state
    span_panel_feed_through_net_energy: _sensor_state
    span_panel_software_version: _sensor_state
    span_panel_outlets_outdoor_by_ac_condenser_power: _sensor_state
    span_panel_outlets_outdoor_by_ac_condenser_produced_energy: _sensor_state
    span_panel_outlets_outdoor_by_ac_condenser_consumed_energy: _sensor_state
    span_panel_outlets_outdoor_by_ac_condenser_net_energy: _sensor_state
    span_panel_dryer_power: _sensor_state
    span_panel_dryer_produced_energy: _sensor_state
    span_panel_dryer_consumed_energy: _sensor_state
    span_panel_dryer_net_energy: _sensor_state
    span_panel_furnace_power: _sensor_state
    span_panel_furnace_produced_energy: _sensor_state
    span_panel_furnace_consumed_energy: _sensor_state
    span_panel_furnace_net_energy: _sensor_state
    span_panel_microwave_power: _sensor_state
    span_panel_microwave_produced_energy: _sensor_state
    span_panel_microwave_consumed_energy: _sensor_state
    span_panel_microwave_net_energy: _sensor_state
    span_panel_oven_power: _sensor_state
    span_panel_oven_produced_energy: _sensor_state
    span_panel_oven_consumed_energy: _sensor_state
    span_panel_oven_net_energy: _sensor_state
    span_panel_outlets_garage_garage_door_opener_power: _sensor_state
    span_panel_outlets_garage_garage_door_opener_produced_energy: _sensor_state
    span_panel_outlets_garage_garage_door_opener_consumed_energy: _sensor_state
    span_panel_outlets_garage_garage_door_opener_net_energy: _sensor_state
    span_panel_lights_dining_room_garage_power: _sensor_state
    span_panel_lights_dining_room_garage_produced_energy: _sensor_state
    span_panel_lights_dining_room_garage_consumed_energy: _sensor_state
    span_panel_lights_dining_room_garage_net_energy: _sensor_state
    span_panel_outlets_laundry_1_power: _sensor_state
    span_panel_outlets_laundry_1_produced_energy: _sensor_state
    span_panel_outlets_laundry_1_consumed_energy: _sensor_state
    span_panel_outlets_laundry_1_net_energy: _sensor_state
    span_panel_lights_hallway_stair_way_power: _sensor_state
    span_panel_lights_hallway_stair_way_produced_energy: _sensor_state
    span_panel_lights_hallway_stair_way_consumed_energy: _sensor_state
    span_panel_lights_hallway_stair_way_net_energy: _sensor_state
    span_panel_lights_outlets_upstairs_power: _sensor_state
    span_panel_lights_outlets_upstairs_produced_energy: _sensor_state
    span_panel_lights_outlets_upstairs_consumed_energy: _sensor_state
    span_panel_lights_outlets_upstairs_net_energy: _sensor_state
    span_panel_tank_electric_resistance_water_heater_power: _sensor_state
    span_panel_tank_electric_resistance_water_heater_produced_energy: _sensor_state
    span_panel_tank_electric_resistance_water_heater_consumed_energy: _sensor_state
    span_panel_tank_electric_resistance_water_heater_net_energy: _sensor_state
    span_panel_outlets_kitchen_gfci_right_side_sink_power: _sensor_state
    span_panel_outlets_kitchen_gfci_right_side_sink_produced_energy: _sensor_state
    span_panel_outlets_kitchen_gfci_right_side_sink_consumed_energy: _sensor_state
    span_panel_outlets_kitchen_gfci_right_side_sink_net_energy: _sensor_state
    span_panel_other_ev_charger_power: _sensor_state
    span_panel_other_ev_charger_produced_energy: _sensor_state
    span_panel_other_ev_charger_consumed_energy: _sensor_state
    span_panel_other_ev_charger_net_energy: _sensor_state
    span_panel_outlets_kitchen_left_side_sink_power: _sensor_state
    span_panel_outlets_kitchen_left_side_sink_produced_energy: _sensor_state
    span_panel_outlets_kitchen_left_side_sink_consumed_energy: _sensor_state
    span_panel_outlets_kitchen_left_side_sink_net_energy: _sensor_state
    span_panel_outlets_laundry_power: _sensor_state
    span_panel_outlets_laundry_produced_energy: _sensor_state
    span_panel_outlets_laundry_consumed_energy: _sensor_state
    span_panel_outlets_laundry_net_energy: _sensor_state
    span_panel_outlets_disposal_outlets_dishwasher_power: _sensor_state
    span_panel_outlets_disposal_outlets_dishwasher_produced_energy: _sensor_state
    span_panel_outlets_disposal_outlets_dishwasher_consumed_energy: _sensor_state
    span_panel_outlets_disposal_outlets_dishwasher_net_energy: _sensor_state
    span_panel_ac_condenser_power: _sensor_state
    span_panel_ac_condenser_produced_energy: _sensor_state
    span_panel_ac_condenser_consumed_energy: _sensor_state
    span_panel_ac_condenser_net_energy: _sensor_state
    span_panel_outlets_dining_room_power: _sensor_state
    span_panel_outlets_dining_room_produced_energy: _sensor_state
    span_panel_outlets_dining_room_consumed_energy: _sensor_state
    span_panel_outlets_dining_room_net_energy: _sensor_state
    span_panel_lights_kitchen_power: _sensor_state
    span_panel_lights_kitchen_produced_energy: _sensor_state
    span_panel_lights_kitchen_consumed_energy: _sensor_state
    span_panel_lights_kitchen_net_energy: _sensor_state
    span_panel_refrigerator_power: _sensor_state
    span_panel_refrigerator_produced_energy: _sensor_state
    span_panel_refrigerator_consumed_energy: _sensor_state
    span_panel_refrigerator_net_energy: _sensor_state
    span_panel_office_outlets_bedroom_hallway_entry_light_lof_power: _sensor_state
    span_panel_office_outlets_bedroom_hallway_entry_light_lof_produced_energy: _sensor_state
    span_panel_office_outlets_bedroom_hallway_entry_light_lof_consumed_energy: _sensor_state
    span_panel_office_outlets_bedroom_hallway_entry_light_lof_net_energy: _sensor_state
    span_panel_unmapped_tab_32_power: _sensor_state
    span_panel_unmapped_tab_32_energy_produced: _sensor_state
    span_panel_unmapped_tab_32_energy_consumed: _sensor_state
    span_panel_unmapped_tab_3_power: _sensor_state
    span_panel_unmapped_tab_3_energy_produced: _sensor_state
    span_panel_unmapped_tab_3_energy_consumed: _sensor_state
    span_panel_unmapped_tab_30_power: _sensor_state
    span_panel_unmapped_tab_30_energy_produced: _sensor_state
    span_panel_unmapped_tab_30_energy_consumed: _sensor_state
    span_panel_unmapped_tab_23_power: _sensor_state
    span_panel_unmapped_tab_23_energy_produced: _sensor_state
    span_panel_unmapped_tab_23_energy_consumed: _sensor_state
    car_charger: _sensor_state

class shopping_list:

    @staticmethod
    def add_item(*, name: str):
        """

        Args:
            name:  Example: Beer"""
        ...

    @staticmethod
    def remove_item(*, name: str):
        """

        Args:
            name:  Example: Beer"""
        ...

    @staticmethod
    def complete_item(*, name: str):
        """

        Args:
            name:  Example: Beer"""
        ...

    @staticmethod
    def incomplete_item(*, name: str):
        """

        Args:
            name:  Example: Beer"""
        ...

    @staticmethod
    def complete_all():
        ...

    @staticmethod
    def incomplete_all():
        ...

    @staticmethod
    def clear_completed_items():
        ...

    @staticmethod
    def sort(*, reverse: bool=False):
        ...

class siren:

    @staticmethod
    def turn_on(*, entity_id: str, tone: str | None=None, volume_level: int | None=None, duration: str | None=None):
        """

        Args:
            entity_id: Entity ID
            tone:  Example: fire
            volume_level:  Example: 0.5
            duration:  Example: 15"""
        ...

    @staticmethod
    def turn_off(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

class solcast_solar:

    @staticmethod
    def clear_all_solcast_data():
        """Deletes the solcast.json file to remove all current solcast site data"""
        ...

    @staticmethod
    def force_update_estimates():
        """Force fetches estimated actuals from Solcast"""
        ...

    @staticmethod
    def force_update_forecasts():
        """Force fetches the forecasts from Solcast"""
        ...

    @staticmethod
    def get_dampening(*, site=None):
        """Get the forecast dampening factors

        Args:
            site:  Example: 1234-5678-9012-3456"""
        ...

    @staticmethod
    def query_estimate_data(*, start_date_time: datetime | None=None, end_date_time: datetime | None=None, undampened=None):
        """List of estimated actuals between start date/time and end date/time

        Args:
            start_date_time:  Example: 2024-10-06T00:00:00Z
            end_date_time:  Example: 2024-10-06T10:00:00Z
            undampened:  Example: false"""
        ...

    @staticmethod
    def query_forecast_data(*, start_date_time: datetime | None=None, end_date_time: datetime | None=None, undampened=None, site=None):
        """List of forecasts between start date/time and end date/time

        Args:
            start_date_time:  Example: 2024-10-06T00:00:00Z
            end_date_time:  Example: 2024-10-06T10:00:00Z
            undampened:  Example: false
            site:  Example: 1234-5678-9012-3456"""
        ...

    @staticmethod
    def remove_hard_limit():
        """Remove set limit"""
        ...

    @staticmethod
    def set_dampening(*, damp_factor=None, site=None):
        """Set the hourly or half-hourly forecast dampening factors

        Args:
            damp_factor:  Example: 1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1
            site:  Example: 1234-5678-9012-3456"""
        ...

    @staticmethod
    def set_hard_limit(*, hard_limit=None):
        """Prevent forecast values being higher than the inverter can produce

        Args:
            hard_limit:  Example: 6.0"""
        ...

    @staticmethod
    def update_forecasts():
        """Fetches the forecasts from Solcast"""
        ...

class sonoff:

    @staticmethod
    def send_command(*, device=None, cmd=None):
        """Sends a command to a device.

        Args:
            device: Device ID to send command to. Example: 1000123456
            cmd: A single command to send. Example: switch"""
        ...

class span_panel:

    @staticmethod
    def cleanup_energy_spikes(*, config_entry_id: str, start_time: datetime, end_time: datetime, dry_run: bool=True) -> dict[str, Any]:
        """IMPORTANT!  Perform a BACKUP and SAVE the dry run JSON. Detect and fix negative energy spikes from a specific SPAN panel's energy sensors caused by firmware updates or resets. Uses the main meter to detect reset timestamps where the cumulative energy value decreased. Adjusts the statistics sum values to restore continuity, eliminating spikes from the energy Dashboard. Only processes statistics within the specified time range. For each sensor, calculates the adjustment needed to fix the discontinuity. When available, also estimates missing energy during the gap by analyzing post-reset consumption rates, providing more accurate energy accounting.

        Args:
            config_entry_id: The config entry ID of the SPAN panel to clean up.
                
            start_time: Local start date and time for the time range to scan (down to seconds). The service automatically expands the query window by 1 hour before this time to ensure spikes at the exact start time can be detected (requires comparison with prior entry). Only spikes within the specified range will be processed.
                
            end_time: Local end date and time for the time range to scan (down to seconds). Can be equal to start_time to target a specific spike time. Only statistics within this time range will be processed.
                
            dry_run: Preview spikes without fixing. Returns list of detected spikes and adjustments. Defaults to true for safety - set to false to actually apply the corrections.
                """
        ...

    @staticmethod
    def undo_stats_adjustments(*, cleanup_result: Any | None=None, entity_id: str | None=None, reset_time: datetime | None=None, adjustment_wh: float | None=None) -> dict[str, Any]:
        """Undo statistics adjustments made by the cleanup_energy_spikes service OR create manual adjustments for testing. Can be used in three ways: 1. Reverse applied cleanup (dry_run=false result): Provide cleanup_result JSON
           containing "adjustments" to undo all changes that were made.
        2. Reverse proposed cleanup (dry_run=true result): Provide cleanup_result JSON
           containing "details" to undo the changes that would have been made.
        3. Manual adjustment: Provide entity_id, reset_time, and optionally adjustment_wh
           to create a specific adjustment.
        WARNING: This modifies your statistics database. Use only for testing or to undo errant cleanup operations!

        Args:
            cleanup_result: JSON result from cleanup_energy_spikes service. Accepts both dry_run=true and dry_run=false results. For dry_run=false results, reverses the applied adjustments. For dry_run=true results, reverses the proposed adjustments. Both effectively undo what cleanup did or would have done. Can be a JSON object or JSON string. When provided, entity_id and reset_time are not required.
                
            entity_id: The entity ID of the sensor to simulate a reset for (e.g., sensor.span_panel_main_meter_consumed_energy). Required only if cleanup_result is not provided.
                
            reset_time: Local date and time when the reset should occur. The statistics sum at this time will be adjusted downward. Required only if cleanup_result is not provided.
                
            adjustment_wh: Adjustment amount in watt-hours. Positive values increase the sum, negative values decrease it. If not specified, drops to 0 (complete reset). The adjustment will propagate to all subsequent statistics entries. Only used when cleanup_result is not provided.
                """
        ...

class _stt_state(StateVal):
    ...

class stt:
    home_assistant_cloud: _stt_state

class _switch_state(StateVal):
    Duration: str
    Enabled: bool
    Shade: str
    Slope: str
    Summary: str
    Type: str
    attribution: str
    entity_picture: str
    restored: bool
    supported_features: int

    def turn_off(self):
        ...

    def turn_on(self):
        ...

    def toggle(self):
        ...

class switch:
    front_yard_standby: _switch_state
    front_yard_rain_delay: _switch_state
    zone_1: _switch_state
    fixed_schedule: _switch_state
    my_home_allow_charging_from_grid: _switch_state
    my_home_storm_watch: _switch_state
    zigbee2mqtt_bridge_permit_join: _switch_state
    garage_c3_1_charger_enable: _switch_state
    motion_sensor_plus_eec694_charger_enable: _switch_state
    motion_sensor_plus_ee1700_charger_enable: _switch_state
    motion_sensor_plus_f974bc_charger_enable: _switch_state
    motion_sensor_plus_f9747c_charger_enable: _switch_state
    motion_sensor_plus_f9747c_engineering_mode: _switch_state
    front_door_motion_detection: _switch_state
    christmas_lights: _switch_state
    lg_webos_tv_cf7f_mute: _switch_state
    unifi_network_trusted_to_ha: _switch_state
    walker5: _switch_state
    walker_iot: _switch_state
    span_panel_outlets_outdoor_by_ac_condenser_breaker: _switch_state
    span_panel_dryer_breaker: _switch_state
    span_panel_furnace_breaker: _switch_state
    span_panel_microwave_breaker: _switch_state
    span_panel_oven_breaker: _switch_state
    span_panel_outlets_garage_garage_door_opener_breaker: _switch_state
    span_panel_lights_dining_room_garage_breaker: _switch_state
    span_panel_lights_hallway_stair_way_breaker: _switch_state
    span_panel_lights_outlets_upstairs_breaker: _switch_state
    span_panel_tank_electric_resistance_water_heater_breaker: _switch_state
    span_panel_outlets_kitchen_gfci_right_side_sink_breaker: _switch_state
    span_panel_other_ev_charger_breaker: _switch_state
    span_panel_outlets_kitchen_left_side_sink_breaker: _switch_state
    span_panel_outlets_disposal_outlets_dishwasher_breaker: _switch_state
    span_panel_ac_condenser_breaker: _switch_state
    span_panel_outlets_dining_room_breaker: _switch_state
    span_panel_lights_kitchen_breaker: _switch_state
    span_panel_refrigerator_breaker: _switch_state
    span_panel_office_outlets_bedroom_hallway_entry_light_lof_breaker: _switch_state

    @staticmethod
    def turn_off(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_on(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

class system_log:

    @staticmethod
    def clear():
        ...

    @staticmethod
    def write(*, message: str, level: Literal['', 'debug', 'info', 'warning', 'error', 'critical']='error', logger: str | None=None):
        """

        Args:
            message:  Example: Something went wrong
            logger:  Example: mycomponent.myplatform"""
        ...

class template:

    @staticmethod
    def reload():
        ...

class timer:

    @staticmethod
    def reload():
        ...

    @staticmethod
    def start(*, entity_id: str, duration: str | None=None):
        """

        Args:
            entity_id: Entity ID
            duration:  Example: 00:01:00 or 60"""
        ...

    @staticmethod
    def pause(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def cancel(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def finish(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def change(*, entity_id: str, duration: str=0):
        """

        Args:
            entity_id: Entity ID
            duration:  Example: 00:01:00, 60 or -60"""
        ...

class _todo_state(StateVal):
    supported_features: int

    def add_item(self, *, item: str, due_date: datetime | None=None, due_datetime: datetime | None=None, description: str | None=None):
        """

        Args:
            item:  Example: Submit income tax return
            due_date:  Example: 2023-11-17
            due_datetime:  Example: 2023-11-17 13:30:00
            description:  Example: A more complete description of the to-do item than that provided by the summary."""
        ...

    def update_item(self, *, item: str, rename: str | None=None, status: Literal['', 'needs_action', 'completed'] | None=None, due_date: datetime | None=None, due_datetime: datetime | None=None, description: str | None=None):
        """

        Args:
            item:  Example: Submit income tax return
            rename:  Example: Something else
            status:  Example: needs_action
            due_date:  Example: 2023-11-17
            due_datetime:  Example: 2023-11-17 13:30:00
            description:  Example: A more complete description of the to-do item than that provided by the summary."""
        ...

    def remove_item(self, item: str):
        """

        Args:
            item:  Example: Submit income tax return"""
        ...

    def get_items(self, status: Literal['', 'needs_action', 'completed']) -> dict[str, Any]:
        """

        Args:
            status:  Example: needs_action"""
        ...

    def remove_completed_items(self):
        ...

class todo:
    shopping_list: _todo_state
    routes: _todo_state

    @staticmethod
    def add_item(*, entity_id: str, item: str, due_date: datetime | None=None, due_datetime: datetime | None=None, description: str | None=None):
        """

        Args:
            entity_id: Entity ID
            item:  Example: Submit income tax return
            due_date:  Example: 2023-11-17
            due_datetime:  Example: 2023-11-17 13:30:00
            description:  Example: A more complete description of the to-do item than that provided by the summary."""
        ...

    @staticmethod
    def update_item(*, entity_id: str, item: str, rename: str | None=None, status: Literal['', 'needs_action', 'completed'] | None=None, due_date: datetime | None=None, due_datetime: datetime | None=None, description: str | None=None):
        """

        Args:
            entity_id: Entity ID
            item:  Example: Submit income tax return
            rename:  Example: Something else
            status:  Example: needs_action
            due_date:  Example: 2023-11-17
            due_datetime:  Example: 2023-11-17 13:30:00
            description:  Example: A more complete description of the to-do item than that provided by the summary."""
        ...

    @staticmethod
    def remove_item(*, entity_id: str, item: str):
        """

        Args:
            entity_id: Entity ID
            item:  Example: Submit income tax return"""
        ...

    @staticmethod
    def get_items(*, entity_id: str, status: Literal['', 'needs_action', 'completed']='needs_action') -> dict[str, Any]:
        """

        Args:
            entity_id: Entity ID
            status:  Example: needs_action"""
        ...

    @staticmethod
    def remove_completed_items(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

class _tts_state(StateVal):

    def speak(self, *, media_player_entity_id: str, message: str, cache: bool=True, language: str | None=None, options: Any | None=None):
        """

        Args:
            message:  Example: My name is hanna
            language:  Example: ru
            options:  Example: platform specific"""
        ...

class tts:
    google_translate_en_com: _tts_state
    home_assistant_cloud: _tts_state

    @staticmethod
    def speak(*, entity_id: str, media_player_entity_id: str, message: str, cache: bool=True, language: str | None=None, options: Any | None=None):
        """

        Args:
            entity_id: Entity ID
            message:  Example: My name is hanna
            language:  Example: ru
            options:  Example: platform specific"""
        ...

    @staticmethod
    def clear_cache():
        ...

    @staticmethod
    def cloud_say(*, entity_id: str, message: str, cache: bool=False, language: str | None=None, options: Any | None=None):
        """Say something using text-to-speech on a media player with cloud.

        Args:
            message:  Example: My name is hanna
            language:  Example: ru
            options:  Example: platform specific"""
        ...

class unifi:

    @staticmethod
    def reconnect_client(*, device_id):
        ...

    @staticmethod
    def remove_clients():
        ...

class _update_state(StateVal):
    auto_update: bool
    display_precision: int
    entity_picture: str
    in_progress: bool
    installed_version: str
    latest_version: str
    release_summary: Any
    release_url: str
    skipped_version: Any
    supported_features: int
    title: str
    update_percentage: Any

    def install(self, *, version: str | None=None, backup: bool | None=None):
        """

        Args:
            version:  Example: 1.0.0"""
        ...

    def skip(self):
        ...

    def clear_skipped(self):
        ...

class update:
    home_assistant_supervisor_update: _update_state
    home_assistant_core_update: _update_state
    home_assistant_operating_system_update: _update_state
    advanced_ssh_web_terminal_update: _update_state
    file_editor_update: _update_state
    ssh_tunnel_for_home_assistant_update: _update_state
    get_hacs_update: _update_state
    hacs_update: _update_state
    span_panel_update: _update_state
    solcast_pv_forecast_update: _update_state
    power_flow_card_plus_update: _update_state
    mosquitto_broker_update: _update_state
    zigbee2mqtt_update: _update_state
    slider_button_card_update: _update_state
    garage_motion: _update_state
    resmed_myair_cpap_sensors_update: _update_state
    material_you_theme_a_fully_featured_implementation_of_material_design_3_update: _update_state
    material_you_utilities_material_design_3_color_theme_generation_and_component_modification_update: _update_state
    matter_server_update: _update_state
    front_door_sensor: _update_state
    random_button: _update_state
    back_window_sensor: _update_state
    sonoff_lan_update: _update_state
    z_wave_js_ui_update: _update_state
    multisensor_7_firmware: _update_state
    solar_card_update: _update_state
    import_statistics_update: _update_state
    mushroom_update: _update_state
    front_door_motion: _update_state
    stairs_motion: _update_state
    acwd_water_usage_update: _update_state
    julia_office_presense: _update_state
    yale_assure_2_lock_sl_keyed_keypad_firmware: _update_state
    u6_pro: _update_state
    usw_flex_mini: _update_state
    walker_home: _update_state
    usw_flex_mini_2: _update_state
    pyscript_update: _update_state

    @staticmethod
    def install(*, entity_id: str, version: str | None=None, backup: bool | None=None):
        """

        Args:
            entity_id: Entity ID
            version:  Example: 1.0.0"""
        ...

    @staticmethod
    def skip(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def clear_skipped(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

class utility_meter:

    @staticmethod
    def reset(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def calibrate(*, entity_id: str, value: str):
        """

        Args:
            entity_id: Entity ID
            value:  Example: 100"""
        ...

class vacuum:

    @staticmethod
    def start(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def pause(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def return_to_base(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def clean_spot(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def locate(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def stop(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_fan_speed(*, entity_id: str, fan_speed: str):
        """

        Args:
            entity_id: Entity ID
            fan_speed:  Example: low"""
        ...

    @staticmethod
    def send_command(*, entity_id: str, command: str, params: Any | None=None):
        """

        Args:
            entity_id: Entity ID
            command:  Example: set_dnd_timer
            params:  Example: { "key": "value" }"""
        ...

class valve:

    @staticmethod
    def open_valve(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def close_valve(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_valve_position(*, entity_id: str, position: int):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def stop_valve(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def toggle(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

class _water_heater_state(StateVal):
    max_temp: int
    min_temp: int
    operation_list: list
    supported_features: int

    def turn_on(self):
        ...

    def turn_off(self):
        ...

    def set_away_mode(self, away_mode: bool):
        ...

    def set_temperature(self, *, temperature: float, operation_mode: str | None=None):
        """

        Args:
            operation_mode:  Example: eco"""
        ...

    def set_operation_mode(self, operation_mode: str):
        """

        Args:
            operation_mode:  Example: eco"""
        ...

class water_heater:
    heat_pump_water_heater: _water_heater_state

    @staticmethod
    def turn_on(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def turn_off(*, entity_id: str):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_away_mode(*, entity_id: str, away_mode: bool):
        """

        Args:
            entity_id: Entity ID"""
        ...

    @staticmethod
    def set_temperature(*, entity_id: str, temperature: float, operation_mode: str | None=None):
        """

        Args:
            entity_id: Entity ID
            operation_mode:  Example: eco"""
        ...

    @staticmethod
    def set_operation_mode(*, entity_id: str, operation_mode: str):
        """

        Args:
            entity_id: Entity ID
            operation_mode:  Example: eco"""
        ...

class _weather_state(StateVal):
    attribution: str
    humidity: int
    precipitation_unit: str
    pressure: float
    pressure_unit: str
    supported_features: int
    temperature: int
    temperature_unit: str
    visibility: float
    visibility_unit: str
    wind_bearing: float
    wind_speed: float
    wind_speed_unit: str

    def get_forecasts(self, type: Literal['', 'daily', 'hourly', 'twice_daily']) -> dict[str, Any]:
        ...

class weather:
    ksjc: _weather_state

    @staticmethod
    def get_forecasts(*, entity_id: str, type: Literal['', 'daily', 'hourly', 'twice_daily']) -> dict[str, Any]:
        """

        Args:
            entity_id: Entity ID"""
        ...

class webostv:

    @staticmethod
    def button(*, entity_id: str, button: str):
        """

        Args:
            button:  Example: LEFT"""
        ...

    @staticmethod
    def command(*, entity_id: str, command: str, payload: Any | None=None) -> dict[str, Any]:
        """

        Args:
            command:  Example: system.launcher/open
            payload:  Example: target: https://www.google.com"""
        ...

    @staticmethod
    def select_sound_output(*, entity_id: str, sound_output: str) -> dict[str, Any]:
        """

        Args:
            sound_output:  Example: external_speaker"""
        ...

class zone:

    @staticmethod
    def reload():
        ...

class zwave_js:

    @staticmethod
    def set_config_parameter(*, parameter: str, value: str, area_id=None, device_id=None, entity_id: str | None=None, endpoint: str=0, bitmask: str | None=None, value_size: int | None=None, value_format: int | None=None):
        """

        Args:
            parameter:  Example: Minimum brightness level
            value:  Example: 5
            area_id:  Example: living_room
            device_id:  Example: 8f4219cfa57e23f6f669c4616c2205e2
            entity_id:  Example: sensor.living_room_temperature
            endpoint:  Example: 1
            value_size:  Example: 1
            value_format:  Example: 1"""
        ...

    @staticmethod
    def bulk_set_partial_config_parameters(*, parameter: str, value: Any, area_id=None, device_id=None, entity_id: str | None=None, endpoint: str=0):
        """

        Args:
            parameter:  Example: 9
            value:  Example: "0x1": 1
                "0x10": 1
                "0x20": 1
                "0x40": 1
                
            area_id:  Example: living_room
            device_id:  Example: 8f4219cfa57e23f6f669c4616c2205e2
            entity_id:  Example: sensor.living_room_temperature
            endpoint:  Example: 1"""
        ...

    @staticmethod
    def refresh_value(*, entity_id: str, refresh_all_values: bool=False):
        """

        Args:
            entity_id:  Example: - sensor.family_room_motion
                - switch.kitchen
                """
        ...

    @staticmethod
    def set_value(*, command_class: str, property: str, value: Any, area_id=None, device_id=None, entity_id: str | None=None, endpoint: str | None=None, property_key: str | None=None, options: Any | None=None, wait_for_result: bool | None=None):
        """

        Args:
            command_class:  Example: 117
            property:  Example: currentValue
            value:  Example: ffbb99
            area_id:  Example: living_room
            device_id:  Example: 8f4219cfa57e23f6f669c4616c2205e2
            entity_id:  Example: sensor.living_room_temperature
            endpoint:  Example: 1
            property_key:  Example: 1"""
        ...

    @staticmethod
    def multicast_set_value(*, command_class: str, property: str, value: Any, area_id=None, device_id=None, entity_id: str | None=None, broadcast: bool | None=None, endpoint: str | None=None, property_key: str | None=None, options: Any | None=None):
        """

        Args:
            command_class:  Example: 117
            property:  Example: currentValue
            value:  Example: ffbb99
            area_id:  Example: living_room
            device_id:  Example: 8f4219cfa57e23f6f669c4616c2205e2
            entity_id:  Example: sensor.living_room_temperature
            broadcast:  Example: True
            endpoint:  Example: 1
            property_key:  Example: 1"""
        ...

    @staticmethod
    def ping(*, area_id=None, device_id=None, entity_id: str | None=None):
        """

        Args:
            area_id:  Example: living_room
            device_id:  Example: 8f4219cfa57e23f6f669c4616c2205e2
            entity_id:  Example: sensor.living_room_temperature"""
        ...

    @staticmethod
    def invoke_cc_api(*, command_class: str, method_name: str, parameters: Any, area_id=None, device_id=None, entity_id: str | None=None, endpoint: str | None=None):
        """

        Args:
            command_class:  Example: 132
            method_name:  Example: setInterval
            parameters:  Example: [1, 1]
            area_id:  Example: living_room
            device_id:  Example: 8f4219cfa57e23f6f669c4616c2205e2
            entity_id:  Example: sensor.living_room_temperature
            endpoint:  Example: 1"""
        ...

    @staticmethod
    def refresh_notifications(*, notification_type: float, area_id=None, device_id=None, entity_id: str | None=None, notification_event: float | None=None):
        """

        Args:
            notification_type:  Example: 1
            area_id:  Example: living_room
            device_id:  Example: 8f4219cfa57e23f6f669c4616c2205e2
            entity_id:  Example: sensor.living_room_temperature
            notification_event:  Example: 1"""
        ...

    @staticmethod
    def set_lock_usercode(*, entity_id: str, code_slot: str, usercode: str):
        """

        Args:
            entity_id: Entity ID
            code_slot:  Example: 1
            usercode:  Example: 1234"""
        ...

    @staticmethod
    def clear_lock_usercode(*, entity_id: str, code_slot: str):
        """

        Args:
            entity_id: Entity ID
            code_slot:  Example: 1"""
        ...

    @staticmethod
    def set_lock_configuration(*, entity_id: str, operation_type: Literal['', 'constant', 'timed'], lock_timeout: int | None=None, auto_relock_time: int | None=None, hold_and_release_time: int | None=None, twist_assist: bool | None=None, block_to_block: bool | None=None):
        """

        Args:
            entity_id: Entity ID
            operation_type:  Example: timed
            lock_timeout:  Example: 1
            auto_relock_time:  Example: 1
            hold_and_release_time:  Example: 1
            twist_assist:  Example: True
            block_to_block:  Example: True"""
        ...

    @staticmethod
    def reset_meter(*, area_id=None, device_id=None, entity_id: str | None=None, meter_type: str | None=None, value: str | None=None):
        """

        Args:
            area_id:  Example: living_room
            device_id:  Example: 8f4219cfa57e23f6f669c4616c2205e2
            entity_id:  Example: sensor.living_room_temperature
            meter_type:  Example: 1
            value:  Example: 5"""
        ...