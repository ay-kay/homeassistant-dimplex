"""Sensor platform for Dimplex integration."""
from __future__ import annotations

from dataclasses import dataclass
from functools import partial
from typing import Any, Callable

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import (
    PERCENTAGE,
    EntityCategory,
    UnitOfDensity,
    UnitOfEnergy,
    UnitOfFrequency,
    UnitOfPower,
    UnitOfPressure,
    UnitOfTemperature,
    UnitOfTime,
    UnitOfVolumeFlowRate,
    REVOLUTIONS_PER_MINUTE,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import (
    DOMAIN,
    VarID,
    WP_STATUS_1_MAP,
    WP_BLOCK_REASON_MAP,
    WP_FAULT_MAP,
    WP_FAULT_DESCRIPTION_MAP,
    SENSOR_FAULT_MAP,
    WP_STATUS_2_MAP,
    VENTILATION_MODE_MAP,
    WW_REQUEST_STATUS_MAP,
)
from .coordinator import DimplexCoordinator


@dataclass(frozen=True, kw_only=True)
class DimplexSensorEntityDescription(SensorEntityDescription):
    """Describes Dimplex sensor entity."""

    variable_id: str
    scale: float = 1.0
    # Added after scaling, for settings stored as a shifted raw value.
    offset: float = 0.0
    value_map: dict[str, str] | None = None
    # When set, the value is combined from a low word (variable_id) and this
    # high word: value = high * 10000 + low (see coordinator.get_combined_value).
    high_variable_id: str | None = None
    # When set and this variable is 2, the raw value counts in 0.1 MWh, not kWh.
    unit_variable_id: str | None = None


SENSOR_DESCRIPTIONS: tuple[DimplexSensorEntityDescription, ...] = (
    # Temperature sensors
    DimplexSensorEntityDescription(
        key="temperature_warmwater",
        variable_id=VarID.TEMP_WARMWATER,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="temperature_return",
        variable_id=VarID.TEMP_RETURN,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="temperature_supply",
        variable_id=VarID.TEMP_SUPPLY,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="temperature_hk",
        variable_id=VarID.TEMP_HK,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="temperature_hk_target",
        variable_id=VarID.TEMP_HK_SOLL,
        scale=0.1,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="temperature_hk_actual",
        variable_id=VarID.TEMP_HK_IST,
        scale=0.1,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="temperature_system_target",
        variable_id=VarID.TEMP_SYSTEM_SOLL,
        scale=0.1,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="temperature_system_actual",
        variable_id=VarID.TEMP_SYSTEM_IST,
        scale=0.1,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="temperature_room_target",
        variable_id=VarID.TEMP_ROOM_SOLL,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="temperature_room_actual",
        variable_id=VarID.TEMP_ROOM_IST,
        scale=0.1,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="temperature_dewpoint",
        variable_id=VarID.TEMP_DEWPOINT,
        scale=0.1,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    # Ventilation temperature sensors
    DimplexSensorEntityDescription(
        key="vent_temp_outside",
        variable_id=VarID.VENT_TEMP_OUTSIDE,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="vent_temp_supply",
        variable_id=VarID.VENT_TEMP_SUPPLY,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="vent_temp_exhaust",
        variable_id=VarID.VENT_TEMP_EXHAUST,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="vent_temp_outgoing",
        variable_id=VarID.VENT_TEMP_OUTGOING,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    # Humidity sensors
    DimplexSensorEntityDescription(
        key="vent_humidity_exhaust",
        variable_id=VarID.VENT_HUMIDITY_EXHAUST,
        scale=0.1,
        device_class=SensorDeviceClass.HUMIDITY,
        native_unit_of_measurement=PERCENTAGE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="vent_humidity_outside",
        variable_id=VarID.VENT_HUMIDITY_OUTSIDE,
        scale=0.1,
        device_class=SensorDeviceClass.HUMIDITY,
        native_unit_of_measurement=PERCENTAGE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    # VOC sensors
    DimplexSensorEntityDescription(
        key="vent_voc_exhaust",
        variable_id=VarID.VENT_VOC_EXHAUST,
        device_class=SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
        native_unit_of_measurement=UnitOfDensity.MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="vent_voc_outside",
        variable_id=VarID.VENT_VOC_OUTSIDE,
        device_class=SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS,
        native_unit_of_measurement=UnitOfDensity.MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    # Ventilation flow sensors
    DimplexSensorEntityDescription(
        key="vent_filter_days",
        variable_id=VarID.VENT_FILTER_DAYS,
        icon="mdi:air-filter",
        native_unit_of_measurement="d",
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="vent_exhaust_flow",
        variable_id=VarID.VENT_EXHAUST_FLOW,
        icon="mdi:fan",
        native_unit_of_measurement="m³/h",
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="vent_supply_flow",
        variable_id=VarID.VENT_SUPPLY_FLOW,
        icon="mdi:fan",
        native_unit_of_measurement="m³/h",
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="vent_supply_fan_speed",
        variable_id=VarID.VENT_SUPPLY_FAN_SPEED,
        icon="mdi:fan",
        native_unit_of_measurement=REVOLUTIONS_PER_MINUTE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="vent_exhaust_fan_speed",
        variable_id=VarID.VENT_EXHAUST_FAN_SPEED,
        icon="mdi:fan",
        native_unit_of_measurement=REVOLUTIONS_PER_MINUTE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    # Compressor stats
    DimplexSensorEntityDescription(
        key="compressor_runtime",
        variable_id=VarID.COMPRESSOR_RUNTIME,
        icon="mdi:timer",
        native_unit_of_measurement=UnitOfTime.HOURS,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    DimplexSensorEntityDescription(
        key="compressor_clocks_total",
        variable_id=VarID.COMPRESSOR_CLOCKS_TOTAL,
        icon="mdi:counter",
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    DimplexSensorEntityDescription(
        key="compressor_clocks_heating",
        variable_id=VarID.COMPRESSOR_CLOCKS_HEATING,
        icon="mdi:counter",
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    DimplexSensorEntityDescription(
        key="compressor_clocks_hotwater",
        variable_id=VarID.COMPRESSOR_CLOCKS_HOTWATER,
        icon="mdi:counter",
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    DimplexSensorEntityDescription(
        key="compressor_clocks_cooling",
        variable_id=VarID.COMPRESSOR_CLOCKS_COOLING,
        icon="mdi:counter",
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    # Status sensors
    DimplexSensorEntityDescription(
        key="wp_status",
        variable_id=VarID.WP_STATUS_1,
        icon="mdi:heat-pump",
        value_map=WP_STATUS_1_MAP,
    ),
    DimplexSensorEntityDescription(
        key="wp_block_reason",
        variable_id=VarID.WP_BLOCK_REASON,
        icon="mdi:lock-alert",
        value_map=WP_BLOCK_REASON_MAP,
    ),
    DimplexSensorEntityDescription(
        key="wp_fault",
        variable_id=VarID.WP_FAULT,
        icon="mdi:alert-circle-outline",
        entity_category=EntityCategory.DIAGNOSTIC,
        value_map=WP_FAULT_MAP,
    ),
    DimplexSensorEntityDescription(
        key="wp_fault_description",
        variable_id=VarID.WP_FAULT,
        icon="mdi:alert-circle-outline",
        entity_category=EntityCategory.DIAGNOSTIC,
        value_map=WP_FAULT_DESCRIPTION_MAP,
    ),
    DimplexSensorEntityDescription(
        key="sensor_fault",
        variable_id=VarID.SENSOR_FAULT,
        icon="mdi:thermometer-alert",
        entity_category=EntityCategory.DIAGNOSTIC,
        value_map=SENSOR_FAULT_MAP,
    ),
    DimplexSensorEntityDescription(
        key="compressor_status",
        variable_id=VarID.WP_STATUS_2,
        icon="mdi:pump",
        value_map=WP_STATUS_2_MAP,
    ),
    DimplexSensorEntityDescription(
        key="ventilation_mode",
        variable_id=VarID.VENTILATION_MODE,
        icon="mdi:fan",
        value_map=VENTILATION_MODE_MAP,
    ),
    DimplexSensorEntityDescription(
        key="ventilation_bypass",
        variable_id=VarID.VENT_BYPASS_STATUS,
        icon="mdi:valve",
    ),
    # Heat/energy meters (thermal kWh, combined from low/high register pairs)
    DimplexSensorEntityDescription(
        key="heat_total",
        variable_id=VarID.HEAT_TOTAL_LOW,
        high_variable_id=VarID.HEAT_TOTAL_HIGH,
        device_class=SensorDeviceClass.ENERGY,
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    DimplexSensorEntityDescription(
        key="heat_heating",
        variable_id=VarID.HEAT_HEATING_LOW,
        high_variable_id=VarID.HEAT_HEATING_HIGH,
        device_class=SensorDeviceClass.ENERGY,
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    DimplexSensorEntityDescription(
        key="heat_hotwater",
        variable_id=VarID.HEAT_HOTWATER_LOW,
        high_variable_id=VarID.HEAT_HOTWATER_HIGH,
        device_class=SensorDeviceClass.ENERGY,
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    DimplexSensorEntityDescription(
        key="environmental_energy",
        variable_id=VarID.ENV_ENERGY_LOW,
        high_variable_id=VarID.ENV_ENERGY_HIGH,
        device_class=SensorDeviceClass.ENERGY,
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    # Resettable counterparts (disabled by default to avoid Energy Dashboard
    # confusion; total_increasing handles the resets if you enable them).
    DimplexSensorEntityDescription(
        key="heat_total_resettable",
        variable_id=VarID.HEAT_TOTAL_RES_LOW,
        high_variable_id=VarID.HEAT_TOTAL_RES_HIGH,
        device_class=SensorDeviceClass.ENERGY,
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        state_class=SensorStateClass.TOTAL_INCREASING,
        entity_registry_enabled_default=False,
    ),
    DimplexSensorEntityDescription(
        key="heat_heating_resettable",
        variable_id=VarID.HEAT_HEATING_RES_LOW,
        high_variable_id=VarID.HEAT_HEATING_RES_HIGH,
        device_class=SensorDeviceClass.ENERGY,
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        state_class=SensorStateClass.TOTAL_INCREASING,
        entity_registry_enabled_default=False,
    ),
    DimplexSensorEntityDescription(
        key="heat_hotwater_resettable",
        variable_id=VarID.HEAT_HOTWATER_RES_LOW,
        high_variable_id=VarID.HEAT_HOTWATER_RES_HIGH,
        device_class=SensorDeviceClass.ENERGY,
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        state_class=SensorStateClass.TOTAL_INCREASING,
        entity_registry_enabled_default=False,
    ),
    DimplexSensorEntityDescription(
        key="environmental_energy_resettable",
        variable_id=VarID.ENV_ENERGY_RES_LOW,
        high_variable_id=VarID.ENV_ENERGY_RES_HIGH,
        device_class=SensorDeviceClass.ENERGY,
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        state_class=SensorStateClass.TOTAL_INCREASING,
        entity_registry_enabled_default=False,
    ),
    # Hot water status
    DimplexSensorEntityDescription(
        key="hot_water_status",
        variable_id=VarID.WW_REQUEST_STATUS,
        value_map=WW_REQUEST_STATUS_MAP,
        icon="mdi:water-boiler",
    ),
    # Operating data
    DimplexSensorEntityDescription(
        key="temperature_outdoor",
        variable_id=VarID.TEMP_OUTDOOR,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="electrical_power",
        variable_id=VarID.ELECTRICAL_POWER,
        scale=10,
        device_class=SensorDeviceClass.POWER,
        native_unit_of_measurement=UnitOfPower.WATT,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="electrical_energy_year",
        variable_id=VarID.ELECTRICAL_ENERGY_YEAR,
        unit_variable_id=VarID.ELECTRICAL_ENERGY_YEAR_UNIT,
        device_class=SensorDeviceClass.ENERGY,
        native_unit_of_measurement=UnitOfEnergy.KILO_WATT_HOUR,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    DimplexSensorEntityDescription(
        key="performance_factor_month",
        variable_id=VarID.PERFORMANCE_FACTOR_MONTH,
        scale=0.01,
        suggested_display_precision=2,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="performance_factor_year",
        variable_id=VarID.PERFORMANCE_FACTOR_YEAR,
        scale=0.01,
        suggested_display_precision=2,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="thermal_power",
        variable_id=VarID.THERMAL_POWER,
        scale=10,
        device_class=SensorDeviceClass.POWER,
        native_unit_of_measurement=UnitOfPower.WATT,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="compressor_frequency",
        variable_id=VarID.COMPRESSOR_FREQUENCY,
        device_class=SensorDeviceClass.FREQUENCY,
        native_unit_of_measurement=UnitOfFrequency.HERTZ,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="flow_rate",
        variable_id=VarID.FLOW_RATE,
        device_class=SensorDeviceClass.VOLUME_FLOW_RATE,
        native_unit_of_measurement=UnitOfVolumeFlowRate.LITERS_PER_HOUR,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="system_pressure",
        variable_id=VarID.SYSTEM_PRESSURE,
        device_class=SensorDeviceClass.PRESSURE,
        native_unit_of_measurement=UnitOfPressure.BAR,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="defrost_count",
        variable_id=VarID.DEFROST_COUNT,
        icon="mdi:snowflake-melt",
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    DimplexSensorEntityDescription(
        key="second_heat_generator_runtime",
        variable_id=VarID.SECOND_HEAT_GENERATOR_RUNTIME,
        icon="mdi:timer",
        native_unit_of_measurement=UnitOfTime.HOURS,
        state_class=SensorStateClass.TOTAL_INCREASING,
    ),
    # Settings, shown read only
    DimplexSensorEntityDescription(
        key="heating_curve_endpoint",
        variable_id=VarID.HEATING_CURVE_ENDPOINT,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        entity_category=EntityCategory.DIAGNOSTIC,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="heating_curve_shift",
        variable_id=VarID.HEATING_CURVE_SHIFT,
        offset=-19,
        icon="mdi:chart-bell-curve",
        native_unit_of_measurement=UnitOfTemperature.KELVIN,
        entity_category=EntityCategory.DIAGNOSTIC,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="heating_hysteresis",
        variable_id=VarID.HEATING_HYSTERESIS,
        icon="mdi:thermometer-lines",
        native_unit_of_measurement=UnitOfTemperature.KELVIN,
        entity_category=EntityCategory.DIAGNOSTIC,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    DimplexSensorEntityDescription(
        key="second_heat_generator_limit",
        variable_id=VarID.SECOND_HEAT_GENERATOR_LIMIT,
        device_class=SensorDeviceClass.TEMPERATURE,
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        entity_category=EntityCategory.DIAGNOSTIC,
        state_class=SensorStateClass.MEASUREMENT,
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Dimplex sensor entities."""
    coordinator: DimplexCoordinator = hass.data[DOMAIN][entry.entry_id]

    coordinator.async_add_supported(
        async_add_entities,
        [
            (description.variable_id, partial(DimplexSensor, coordinator, description))
            for description in SENSOR_DESCRIPTIONS
        ],
    )


class DimplexSensor(CoordinatorEntity[DimplexCoordinator], SensorEntity):
    """Representation of a Dimplex sensor."""

    entity_description: DimplexSensorEntityDescription
    _attr_has_entity_name = True

    def __init__(
        self,
        coordinator: DimplexCoordinator,
        description: DimplexSensorEntityDescription,
    ) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator)
        self.entity_description = description
        self._attr_unique_id = f"{coordinator.client.device_id}_{description.key}"
        self._attr_device_info = {
            "identifiers": {(DOMAIN, coordinator.client.device_id)},
            "name": "Dimplex Heat Pump",
            "manufacturer": "Dimplex",
            "model": "Heat Pump",
        }
        self._attr_translation_key = description.key

    @property
    def native_value(self) -> Any:
        """Return the state of the sensor."""
        desc = self.entity_description

        if desc.value_map:
            return self.coordinator.get_mapped_value(
                desc.variable_id,
                desc.value_map,
            )

        if desc.high_variable_id:
            return self.coordinator.get_combined_value(
                desc.variable_id,
                desc.high_variable_id,
                scale=desc.scale,
            )

        scale = desc.scale
        if desc.unit_variable_id:
            unit = self.coordinator.get_value(desc.unit_variable_id)
            if unit is None and self.coordinator.is_supported(desc.unit_variable_id):
                # Guessing the unit could look like a meter reset
                return None
            if str(unit) == "2":
                scale *= 100
        value = self.coordinator.get_value(desc.variable_id, scale=scale)
        if value is not None and desc.offset:
            return float(value) + desc.offset
        return value
