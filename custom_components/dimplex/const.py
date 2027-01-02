"""Constants for the Dimplex integration."""
from typing import Final

DOMAIN: Final = "dimplex"

# OAuth2 Configuration
OAUTH2_AUTHORIZE_URL: Final = "https://gdtsb2c.b2clogin.com/gdtsb2c.onmicrosoft.com/B2C_1_signinsignupext/oauth2/v2.0/authorize"
OAUTH2_TOKEN_URL: Final = "https://gdtsb2c.b2clogin.com/gdtsb2c.onmicrosoft.com/B2C_1_signinsignupext/oauth2/v2.0/token"
OAUTH2_CLIENT_ID: Final = "88e2acca-0feb-4479-9b22-daba08172c94"
OAUTH2_REDIRECT_URI: Final = "http://127.0.0.1:61337/"
OAUTH2_SCOPE: Final = f"{OAUTH2_CLIENT_ID} offline_access"

# API Configuration
API_BASE_URL: Final = "https://prod.homecloud.dimplex.de/api/v1"
API_USER_AGENT: Final = "QtOAuth/1.0 (+https://www.qt.io)"

# Polling interval in seconds
DEFAULT_SCAN_INTERVAL: Final = 60

# The cloud sometimes leaves out values in a single answer. Keep the last value
# for this many polls before the entity turns unknown.
MAX_MISSED_POLLS: Final = 3

# Bypass toggle behavior: writing 1 to 2212i edge-triggers a toggle of the
# bypass state (2214i). The flag must be reset to 0 afterwards so the next
# write of 1 is detected as a fresh trigger. Since the request travels via
# the Dimplex cloud, the state change is not immediate.
BYPASS_TOGGLE_POLL_INTERVAL: Final = 2  # seconds between status reads
BYPASS_TOGGLE_TIMEOUT: Final = 60  # max seconds to wait for state to flip

# Configuration keys
CONF_DEVICE_ID: Final = "device_id"
CONF_ACCESS_TOKEN: Final = "access_token"
CONF_REFRESH_TOKEN: Final = "refresh_token"

# Variable IDs
class VarID:
    """Variable IDs for Dimplex API."""
    # Bypass & Ventilation Control (writable)
    VENTILATION_BYPASS_SWITCH: Final = "2212i"
    VENTILATION_MODE: Final = "2208i"
    
    # Temperature readings
    TEMP_WARMWATER: Final = "1305a"
    TEMP_RETURN: Final = "1294a"
    TEMP_SUPPLY: Final = "1300a"
    TEMP_HK: Final = "500a"
    TEMP_HK_SOLL: Final = "1620i"
    TEMP_HK_IST: Final = "1621i"
    TEMP_SYSTEM_SOLL: Final = "1574i"
    TEMP_SYSTEM_IST: Final = "1575i"
    TEMP_ROOM_SOLL: Final = "502a"
    TEMP_ROOM_IST: Final = "1209i"
    TEMP_DEWPOINT: Final = "1653i"
    
    # Ventilation temperatures
    VENT_TEMP_OUTSIDE: Final = "2225a"
    VENT_TEMP_SUPPLY: Final = "2226a"
    VENT_TEMP_EXHAUST: Final = "2227a"
    VENT_TEMP_OUTGOING: Final = "2228a"
    
    # Ventilation readings
    VENT_HUMIDITY_EXHAUST: Final = "2539i"
    VENT_HUMIDITY_OUTSIDE: Final = "2540i"
    VENT_VOC_EXHAUST: Final = "2543i"
    VENT_VOC_OUTSIDE: Final = "2542i"
    VENT_BYPASS_STATUS: Final = "2214i"
    VENT_FILTER_DAYS: Final = "2219i"
    VENT_EXHAUST_FLOW: Final = "2242i"
    VENT_SUPPLY_FLOW: Final = "2256i"
    VENT_SUPPLY_FAN_SPEED: Final = "2243i"
    VENT_EXHAUST_FAN_SPEED: Final = "2229i"
    
    # Compressor stats
    COMPRESSOR_RUNTIME: Final = "1617i"
    COMPRESSOR_CLOCKS_TOTAL: Final = "1491i"
    COMPRESSOR_CLOCKS_HEATING: Final = "1492i"
    COMPRESSOR_CLOCKS_HOTWATER: Final = "1493i"
    COMPRESSOR_CLOCKS_COOLING: Final = "1495i"
    
    # Hot water
    WW_SETPOINT: Final = "1042i"        # P_WW_SOLL - hot water setpoint (degC)
    WW_BLOCK_EXT: Final = "771d"        # WW_Sp_Ext - external hot water block
    WW_REQUEST_STATUS: Final = "1592i"  # Anz_Anf_Ww - request/block status

    # Climate control (room-regulated heating circuit 1)
    # 502a is the base room setpoint (a plain degC float). Note 1629i is the
    # EFFECTIVE setpoint = 502a + room-regulation raise (816i), so it reads
    # higher and must not be used as the writable setpoint.
    ROOM_SETPOINT_HK1: Final = "502a"
    ROOM_TEMP_HK1: Final = "1632i"  # Hk1_Raum_Temp - actual room temperature (x0.1)
    OPERATING_MODE: Final = "714i"  # BA_aktiv - persistent operating mode (Betriebsart)

    # Heat/energy meters (thermal kWh). Each counter is split across a low word
    # (0-9999) and a high word (x10000 steps): value = high * 10000 + low.
    HEAT_TOTAL_LOW: Final = "1660i"        # heat pump total (heating + hot water)
    HEAT_TOTAL_HIGH: Final = "1661i"
    HEAT_HEATING_LOW: Final = "1663i"      # heating
    HEAT_HEATING_HIGH: Final = "1664i"
    HEAT_HOTWATER_LOW: Final = "1669i"     # hot water
    HEAT_HOTWATER_HIGH: Final = "1670i"
    ENV_ENERGY_LOW: Final = "1644i"        # environmental (ambient) energy
    ENV_ENERGY_HIGH: Final = "1645i"
    # Resettable counterparts of the above
    HEAT_TOTAL_RES_LOW: Final = "1672i"
    HEAT_TOTAL_RES_HIGH: Final = "1673i"
    HEAT_HEATING_RES_LOW: Final = "1675i"
    HEAT_HEATING_RES_HIGH: Final = "1676i"
    HEAT_HOTWATER_RES_LOW: Final = "1681i"
    HEAT_HOTWATER_RES_HIGH: Final = "1682i"
    ENV_ENERGY_RES_LOW: Final = "1647i"
    ENV_ENERGY_RES_HIGH: Final = "1648i"

    # Status
    SMARTGRID: Final = "1246d"
    WP_STATUS_1: Final = "1586i"
    WP_STATUS_2: Final = "1500d"

    # Operating data. IDs as in the Dimplex wiki (MQTT data points, NWPM) and
    # https://github.com/p-atr/pydimplex-nwpm
    TEMP_OUTDOOR: Final = "1301a"
    FLOW_RATE: Final = "1472i"
    COMPRESSOR_FREQUENCY: Final = "1550i"
    THERMAL_POWER: Final = "2666i"      # x10 W
    ELECTRICAL_POWER: Final = "2668i"   # x10 W
    # kWh in the current year, as in the charts on the display. Not in the wiki.
    # 3633i is the previous year, 3634i the one before.
    ELECTRICAL_ENERGY_YEAR: Final = "3632i"
    # Heat divided by electricity, x0.01
    PERFORMANCE_FACTOR_MONTH: Final = "3690i"
    PERFORMANCE_FACTOR_YEAR: Final = "3691i"
    # Unit of ELECTRICAL_ENERGY_YEAR: 2 = steps of 0.1 MWh, otherwise kWh
    ELECTRICAL_ENERGY_YEAR_UNIT: Final = "3770i"
    DEFROST_COUNT: Final = "1978i"
    SYSTEM_PRESSURE: Final = "556a"
    SECOND_HEAT_GENERATOR_RUNTIME: Final = "1382i"

    # Settings of heating circuit 1 and the second heat generator (read only here)
    HEATING_CURVE_ENDPOINT: Final = "766i"
    HEATING_CURVE_SHIFT: Final = "767i"  # 0-38, 19 = no shift
    HEATING_HYSTERESIS: Final = "701a"
    SECOND_HEAT_GENERATOR_LIMIT: Final = "750i"

    # Variables addressed by name (the cloud accepts names in "variableIds")
    WP_BLOCK_REASON: Final = "Sperr_Wp_Wert"
    WP_FAULT: Final = "Stoerung_Wert"
    SENSOR_FAULT: Final = "532i"  # which sensor, when WP_FAULT is 15


# All variable IDs for bulk reading
ALL_VARIABLE_IDS: Final = [
    VarID.VENTILATION_BYPASS_SWITCH,
    VarID.VENTILATION_MODE,
    VarID.TEMP_WARMWATER,
    VarID.TEMP_RETURN,
    VarID.TEMP_SUPPLY,
    VarID.TEMP_HK,
    VarID.TEMP_HK_SOLL,
    VarID.TEMP_HK_IST,
    VarID.TEMP_SYSTEM_SOLL,
    VarID.TEMP_SYSTEM_IST,
    VarID.TEMP_ROOM_SOLL,
    VarID.TEMP_ROOM_IST,
    VarID.TEMP_DEWPOINT,
    VarID.VENT_TEMP_OUTSIDE,
    VarID.VENT_TEMP_SUPPLY,
    VarID.VENT_TEMP_EXHAUST,
    VarID.VENT_TEMP_OUTGOING,
    VarID.VENT_HUMIDITY_EXHAUST,
    VarID.VENT_HUMIDITY_OUTSIDE,
    VarID.VENT_VOC_EXHAUST,
    VarID.VENT_VOC_OUTSIDE,
    VarID.VENT_BYPASS_STATUS,
    VarID.VENT_FILTER_DAYS,
    VarID.VENT_EXHAUST_FLOW,
    VarID.VENT_SUPPLY_FLOW,
    VarID.VENT_SUPPLY_FAN_SPEED,
    VarID.VENT_EXHAUST_FAN_SPEED,
    VarID.COMPRESSOR_RUNTIME,
    VarID.COMPRESSOR_CLOCKS_TOTAL,
    VarID.COMPRESSOR_CLOCKS_HEATING,
    VarID.COMPRESSOR_CLOCKS_HOTWATER,
    VarID.COMPRESSOR_CLOCKS_COOLING,
    VarID.SMARTGRID,
    VarID.WP_STATUS_1,
    VarID.WP_STATUS_2,
    VarID.ROOM_TEMP_HK1,
    VarID.OPERATING_MODE,
    VarID.WP_BLOCK_REASON,
    VarID.WP_FAULT,
    VarID.SENSOR_FAULT,
    VarID.HEAT_TOTAL_LOW,
    VarID.HEAT_TOTAL_HIGH,
    VarID.HEAT_HEATING_LOW,
    VarID.HEAT_HEATING_HIGH,
    VarID.HEAT_HOTWATER_LOW,
    VarID.HEAT_HOTWATER_HIGH,
    VarID.ENV_ENERGY_LOW,
    VarID.ENV_ENERGY_HIGH,
    VarID.HEAT_TOTAL_RES_LOW,
    VarID.HEAT_TOTAL_RES_HIGH,
    VarID.HEAT_HEATING_RES_LOW,
    VarID.HEAT_HEATING_RES_HIGH,
    VarID.HEAT_HOTWATER_RES_LOW,
    VarID.HEAT_HOTWATER_RES_HIGH,
    VarID.ENV_ENERGY_RES_LOW,
    VarID.ENV_ENERGY_RES_HIGH,
    VarID.WW_SETPOINT,
    VarID.WW_BLOCK_EXT,
    VarID.WW_REQUEST_STATUS,
    VarID.TEMP_OUTDOOR,
    VarID.FLOW_RATE,
    VarID.COMPRESSOR_FREQUENCY,
    VarID.THERMAL_POWER,
    VarID.ELECTRICAL_POWER,
    VarID.ELECTRICAL_ENERGY_YEAR,
    VarID.PERFORMANCE_FACTOR_MONTH,
    VarID.PERFORMANCE_FACTOR_YEAR,
    VarID.ELECTRICAL_ENERGY_YEAR_UNIT,
    VarID.DEFROST_COUNT,
    VarID.SYSTEM_PRESSURE,
    VarID.SECOND_HEAT_GENERATOR_RUNTIME,
    VarID.HEATING_CURVE_ENDPOINT,
    VarID.HEATING_CURVE_SHIFT,
    VarID.HEATING_HYSTERESIS,
    VarID.SECOND_HEAT_GENERATOR_LIMIT,
]

# Status mappings
# Raw value = cloud value * 10 (e.g. 10 -> 1.0 -> Defrost). Source: Dimplex Home Cloud
# /wpm/status_value_translation (Status_Wert). Existing texts are kept for compatibility.
WP_STATUS_1_MAP: Final = {
    "0": "Off",
    "1": "Off",
    "2": "Floor Heating",
    "3": "Swimming pool",
    "4": "Hot Water",
    "5": "Cooling",
    "6": "Energy opt.",
    "10": "Defrost",
    "11": "Flow rate monitoring",
    "12": "Waiting time",
    "24": "Delay operating mode switching",
    "30": "Block",
}

WP_STATUS_2_MAP: Final = {
    "0": "Off",
    "1": "Active",
}

# Operating mode (Betriebsart, 714i) - the persistent operating mode.
# Distinct from WP_STATUS_1 (1586i), which is the current live status.
OPERATING_MODE_MAP: Final = {
    "0": "Sommer (nur Warmwasser)",
    "1": "Winter",
    "2": "Urlaub",
    "3": "Party",
    "4": "2. Wärmeerzeuger",
    "5": "Kühlen",
    "6": "Auto",
}

# Reverse mapping for setting the operating mode
OPERATING_MODE_TO_VALUE: Final = {v: k for k, v in OPERATING_MODE_MAP.items()}

WW_REQUEST_STATUS_MAP: Final = {
    "0": "No request",
    "1": "Request",
    "2": "Blocked",
}

VENTILATION_MODE_MAP: Final = {
    "0": "Off",
    "1": "Auto",
    "2": "Level 1",
    "3": "Level 2",
    "4": "Level 3",
}

# Reverse mapping for setting ventilation mode
VENTILATION_MODE_TO_VALUE: Final = {v: k for k, v in VENTILATION_MODE_MAP.items()}

# Block reason (Sperr_Wp_Wert). Raw value = cloud value * 10 (15 -> 1.5 -> Utility block).
# Texts follow the cloud's English names; obvious typos/inconsistencies are corrected
# (checked against the German names, e.g. 55 "Vorlauf Min." -> "Flow min.").
WP_BLOCK_REASON_MAP: Final = {
    "0": "No block",
    "1": "p0 monitoring",
    "2": "Volume flow",
    "3": "Heat pump",
    "5": "Function control",
    "6": "Operating limit high temperature",
    "7": "System control",
    "8": "Delay",
    "9": "Pump flow",
    "10": "Minimum pause time",
    "11": "Line load",
    "12": "Switch cycle block",
    "13": "Domestic hot water reheating",
    "14": "Renewable",
    "15": "Utility block",
    "16": "Soft starter",
    "17": "Flow",
    "18": "2nd heat generator",
    "19": "High pressure",
    "20": "Low pressure",
    "21": "Operating limit",
    "22": "4 way valve",
    "23": "System limit",
    "24": "Load primary circuit",
    "25": "Block external",
    "26": "Communication fault",
    "27": "Startup circuit",
    "29": "Inverter block",
    "30": "Max. Block",
    "31": "Warm up",
    "32": "Max. operating mode switches",
    "33": "EVD Init.",
    "34": "2nd heat generator",
    "35": "Fault",
    "38": "Master communication HP",
    "39": "Master fault HP",
    "51": "Heat source min.",
    "52": "Heat source max.",
    "53": "Return min.",
    "54": "Return max.",
    "55": "Flow min.",
    "56": "Flow max.",
    "57": "Propane sensor communication",
}

# Fault code (Stoerung_Wert). Shows the raw number on purpose, so that automations
# can compare it; WP_FAULT_DESCRIPTION_MAP has the texts.
WP_FAULT_MAP: Final = {
    "0": "No fault",
}

# Texts of the fault codes (Stoerung_Wert, 531i). Source: fault table in the Dimplex
# wiki (MQTT); 5, 7, 8, 11, 17 and 32 are only in the variable list of the Dimplex
# Home app. Unknown codes fall back to the raw number (see
# coordinator.get_mapped_value).
WP_FAULT_DESCRIPTION_MAP: Final = {
    "0": "No fault",
    "1": "Fault N17.1",
    "2": "Fault N17.2",
    "3": "Fault N17.3",
    "4": "Fault N17.4",
    "5": "Fault N17",
    "6": "Electronic expansion valve",
    "7": "RTH Econ",
    "8": "Outdoor unit",
    "10": "WPIO",
    "11": "Electronic expansion valve 2",
    "12": "Inverter",
    "13": "WQIF",
    "15": "Sensor",
    "16": "Low pressure brine",
    "17": "Startup circuit",
    "19": "Primary circuit",
    "20": "Defrost",
    "21": "Low pressure brine",
    "22": "Hot water",
    "23": "Compressor load",
    "24": "Coding",
    "25": "Low pressure",
    "26": "Frost protection",
    "28": "High pressure",
    "29": "Temperature difference",
    "30": "Hot gas thermostat",
    "31": "Flow rate",
    "32": "Warm up",
}

# Sensor fault (532i). Source: sensor fault table in the Dimplex wiki (MQTT).
SENSOR_FAULT_MAP: Final = {
    "0": "No fault",
    "1": "Outdoor (R1)",
    "2": "Return (R2)",
    "3": "Hot water (R3)",
    "4": "Coding (R7)",
    "5": "Flow (R9)",
    "6": "Heating circuit 2 (R5)",
    "7": "Heating circuit 3 (R13)",
    "8": "Renewable (R13)",
    "9": "Room 1",
    "10": "Room 2",
    "11": "Heat source outlet (R6)",
    "12": "Heat source inlet (R24)",
    "14": "Collector (R23)",
    "15": "Low pressure (R25)",
    "16": "High pressure (R26)",
    "17": "Room humidity 1",
    "18": "Room humidity 2",
    "19": "Frost protection cooling",
    "20": "Hot gas",
    "21": "Return (R2.1)",
    "22": "Swimming pool (R20)",
    "23": "Flow passive cooling (R11)",
    "24": "Return passive cooling (R4)",
    "26": "Solar storage tank (R22)",
    "28": "Heating demand (R2.2)",
    "29": "RTM Econ",
    "30": "Cooling demand (R39)",
    "37": "Oil temperature compressor 1",
    "39": "Oil temperature compressor 2",
    "41": "Hot gas compressor 1",
    "43": "Hot gas compressor 2",
    "45": "Evaporator air inlet",
    "48": "Flow rate secondary circuit",
    "49": "Pressure secondary circuit",
    "50": "Flow rate primary circuit",
    "51": "Pressure primary circuit",
    "52": "Suction gas",
}
