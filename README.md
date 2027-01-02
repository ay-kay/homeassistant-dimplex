# Dimplex Wärmepumpe in Home Assistant

Custom Component zur Integration von Dimplex Wärmepumpen (getestet mit "System M") in Home Assistant über die Dimplex Home Cloud API.

## ✨ Features

- 🔐 **Einfacher Login** - Mit Benutzername/Passwort (wie in der Dimplex App)
- 🔄 **Automatischer Token Refresh** - OAuth2 Tokens werden automatisch erneuert
- 📱 **Automatische Geräteerkennung** - Wähle dein Gerät aus einer Liste
- 🌡️ **30+ Sensoren** - Temperaturen, Lüftung, Verdichter-Statistiken
- 🎛️ **Dimplex Air** - Steuerung angeschlossener Dimplex Air Wohnraumlüftungen (Lüftungsstufen und Bypass-Schalter)

## 📦 Unterstützte Geräte

Diese Integration wurde getestet mit:

- **Dimplex System M** (Split 9) + **System M Air**
- Weitere Dimplex Wärmepumpen mit Home Cloud Anbindung könnten ebenfalls funktionieren

Eine Gerätekonfiguration ist nicht nötig: Die Cloud meldet für jede Variable, ob die Wärmepumpe sie unterstützt. Entities für nicht vorhandene Funktionen (z. B. Lüftung, Kühlung, Raumregelung) werden nicht angelegt. Liefert eine Variable später doch einen Wert, kommt die Entity automatisch dazu. Entities, die eine frühere Version angelegt hat, zeigt Home Assistant als nicht mehr bereitgestellt an; sie können gelöscht werden.

## 🚀 Installation

### HACS (empfohlen)

1. Öffne HACS in Home Assistant
2. Klicke auf **Integrationen**
3. Klicke auf die drei Punkte oben rechts → **Benutzerdefinierte Repositories**
4. Füge hinzu:
   - **Repository**: `https://github.com/ay-kay/homeassistant-dimplex`
   - **Kategorie**: Integration
5. Klicke auf **Hinzufügen**
6. Suche nach "Dimplex" und klicke auf **Herunterladen**
7. **Starte Home Assistant neu**

### Manuelle Installation

1. Lade das [neueste Release](https://github.com/ay-kay/homeassistant-dimplex/releases) herunter
2. Entpacke und kopiere den `custom_components/dimplex` Ordner nach `config/custom_components/`
3. Starte Home Assistant neu

## ⚙️ Konfiguration

1. Gehe zu **Einstellungen → Geräte & Dienste**
2. Klicke auf **+ Integration hinzufügen**
3. Suche nach **"Dimplex"**
4. Wähle **"Mit Benutzername und Passwort anmelden"**
5. Gib deine Dimplex-Kontodaten ein (die gleichen wie in der Dimplex App)
6. Wähle dein Gerät aus der Liste

## 📊 Entities

### Sensoren - Temperaturen

| Entity | Beschreibung |
|--------|--------------|
| `sensor.dimplex_heat_pump_temperature_warmwater` | Warmwasser Temperatur |
| `sensor.dimplex_heat_pump_temperature_supply` | Vorlauf Temperatur |
| `sensor.dimplex_heat_pump_temperature_return` | Rücklauf Temperatur |
| `sensor.dimplex_heat_pump_temperature_hk_target` | Heizkreis Solltemperatur |
| `sensor.dimplex_heat_pump_temperature_hk_actual` | Heizkreis Isttemperatur |
| `sensor.dimplex_heat_pump_temperature_room_target` | Raum Solltemperatur |
| `sensor.dimplex_heat_pump_temperature_room_actual` | Raum Isttemperatur |
| `sensor.dimplex_heat_pump_temperature_dewpoint` | Taupunkt |

### Sensoren - Lüftung

| Entity | Beschreibung |
|--------|--------------|
| `sensor.dimplex_heat_pump_vent_temp_outside` | Außenluft Temperatur |
| `sensor.dimplex_heat_pump_vent_temp_supply` | Zuluft Temperatur |
| `sensor.dimplex_heat_pump_vent_temp_exhaust` | Abluft Temperatur |
| `sensor.dimplex_heat_pump_vent_temp_outgoing` | Fortluft Temperatur |
| `sensor.dimplex_heat_pump_vent_humidity_exhaust` | Abluft Feuchtigkeit |
| `sensor.dimplex_heat_pump_vent_humidity_outside` | Außenluft Feuchtigkeit |
| `sensor.dimplex_heat_pump_vent_voc_exhaust` | Abluft VOC |
| `sensor.dimplex_heat_pump_vent_filter_days` | Filterrestlaufzeit (Tage) |
| `sensor.dimplex_heat_pump_vent_exhaust_flow` | Abluft Volumenstrom |
| `sensor.dimplex_heat_pump_vent_supply_flow` | Zuluft Volumenstrom |

### Sensoren - Verdichter

| Entity | Beschreibung |
|--------|--------------|
| `sensor.dimplex_heat_pump_compressor_runtime` | Verdichter Laufzeit (Stunden) |
| `sensor.dimplex_heat_pump_compressor_clocks_total` | Verdichter Takte Gesamt |
| `sensor.dimplex_heat_pump_compressor_clocks_heating` | Verdichter Takte Heizung |
| `sensor.dimplex_heat_pump_compressor_clocks_hotwater` | Verdichter Takte Warmwasser |
| `sensor.dimplex_heat_pump_compressor_status` | Verdichter Status |
| `sensor.dimplex_heat_pump_block_reason` | Sperrgrund der Wärmepumpe (z. B. EVU Sperre, Hochdruck) |
| `sensor.dimplex_heat_pump_fault` | Störung (No fault bzw. Fehlercode, Diagnose) |
| `sensor.dimplex_heat_pump_fault_description` | Störung als Text (z. B. High pressure, Flow rate; unbekannte Codes als Zahl, Diagnose) |
| `sensor.dimplex_heat_pump_sensor_fault` | Welcher Fühler gestört ist, wenn die Störung "Sensor" lautet (Diagnose) |
| `sensor.dimplex_heat_pump_defrost_cycles` | Anzahl der Abtauvorgänge |

### Sensoren - Betriebsdaten und Einstellungen

Nur lesend.

| Entity | Beschreibung |
|--------|--------------|
| `sensor.dimplex_heat_pump_outdoor_temperature` | Außentemperatur |
| `sensor.dimplex_heat_pump_electrical_power` | Elektrische Leistung (W) |
| `sensor.dimplex_heat_pump_electrical_energy_this_year` | Elektrische Energie im laufenden Jahr (kWh, wie in den Diagrammen am Display) |
| `sensor.dimplex_heat_pump_performance_factor_this_month` | Arbeitszahl im laufenden Monat (Wärme / Strom) |
| `sensor.dimplex_heat_pump_performance_factor_this_year` | Arbeitszahl im laufenden Jahr (Wärme / Strom) |
| `sensor.dimplex_heat_pump_thermal_power` | Heizleistung (W) |
| `sensor.dimplex_heat_pump_compressor_frequency` | Verdichter Frequenz |
| `sensor.dimplex_heat_pump_flow_rate` | Durchfluss |
| `sensor.dimplex_heat_pump_system_pressure` | Anlagendruck |
| `sensor.dimplex_heat_pump_second_heat_generator_runtime` | 2. Wärmeerzeuger Laufzeit (Stunden, z. B. Heizstab) |
| `sensor.dimplex_heat_pump_heating_curve_end_point` | Heizkurvenendpunkt |
| `sensor.dimplex_heat_pump_heating_curve_shift` | Heizkurve Parallelverschiebung (K, 0 = keine Verschiebung) |
| `sensor.dimplex_heat_pump_heating_hysteresis` | Heizkreis Hysterese |
| `sensor.dimplex_heat_pump_second_heat_generator_limit_temperature` | 2. Wärmeerzeuger Grenztemperatur (darunter darf der 2. Wärmeerzeuger laufen) |

### Steuerung

| Entity | Beschreibung |
|--------|--------------|
| `switch.dimplex_heat_pump_ventilation_bypass` | Lüftung Bypass ein/aus |
| `select.dimplex_heat_pump_ventilation_mode` | Lüftungsstufe (Off/Auto/Level 1-3) |


## 🔧 Troubleshooting

### Login funktioniert nicht

Die Integration verwendet den gleichen Auth-Flow wie die Dimplex App:
- Prüfe, ob du dich mit den gleichen Daten in der Dimplex App anmelden kannst
- Verwende die manuelle Token-Methode als Fallback

### Keine Geräte gefunden

Falls die automatische Geräteerkennung fehlschlägt:
1. Wähle "Manuell mit Refresh Token" beim Setup
2. Die Device ID findest du in der Dimplex App unter Geräteeinstellungen
3. Format: `sn-UHI-mac-XX-XX-XX-XX-XX-XX`

### Token abgelaufen

Bei abgelaufenem Token erscheint eine Benachrichtigung. Klicke darauf und melde dich neu an.

### Einzelne Werte fehlen kurz

Die Cloud lässt in einzelnen Antworten Werte aus. Die Integration behält dann bis zu drei Abfragen lang (etwa drei Minuten) den letzten Wert, danach wird die Entity `unknown` (Sensoren mit Text: `Unknown`).

### Debug-Logging aktivieren

Füge folgendes zu `configuration.yaml` hinzu:

```yaml
logger:
  default: info
  logs:
    custom_components.dimplex: debug
```

## ⚠️ Disclaimer

Diese Integration ist ein inoffizielles Community-Projekt und steht in keiner Verbindung zu Glen Dimplex. Die Nutzung erfolgt auf eigene Gefahr.
