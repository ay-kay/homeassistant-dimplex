# Registers of the Dimplex cloud

What the variables of `variable_read` mean, as far as they are known. All of them were read on one
System M (gateway type `uhi`, December 2026). Other heat pumps support other registers.

The column **Known from** says how sure the meaning is:

- **display**: compared with the values the heat pump's own display shows, they match
- **wiki**: in the official [data point list for MQTT](https://dimplex.atlassian.net/wiki/spaces/DW/pages/3455057921)
- **app**: only the name and description used by the Dimplex Home app, not verified

## Basics

- The suffix is the type: `a` analog (decimal number), `d` digital (0/1), `i` integer. The wiki writes `u` for
  some integers; `531u` and `531i` are the same register.
- A variable can also be requested by its name, e.g. `Stoerung_Wert` instead of `531i`.
- Every variable in the answer has its own status: `200` with a value, `400` unknown,
  `406` not supported by this heat pump.
- Read slowly. Three parallel requests with 200 variables each left the integration without values for a minute.

## Energy history

The same numbers as in the charts on the display. Newest value first. At the end of a period every value moves on
by one register. Whole kWh; the performance factor (heat divided by electricity) is stored x100.

| Period | Heat | Electricity | Environmental energy | Performance factor | Values |
|---|---|---|---|---|---|
| Days | `3500i`-`3511i` | `3572i`-`3583i` | `3740i`-`3751i` | - | 12 |
| Weeks | `3512i`-`3523i` | `3584i`-`3595i` | `3752i`-`3763i` | - | 12 |
| Months | `3524i`-`3559i` | `3596i`-`3631i` | `3738i`, then `3692i`-`3726i` | `3690i`, then `3644i`-`3678i` | 36 |
| Years | `3560i`-`3571i` | `3632i`-`3643i` | `3739i`, then `3727i`-`3737i` | `3691i`, then `3679i`-`3689i` | 12 |

Known from: display (heat and electricity of all finished periods), app (names `kpi_*`).

**Unit:** `3767i` heat per month, `3768i` heat per year, `3769i` electricity per month, `3770i` electricity per year.
The app shows MWh and multiplies the value by 0.1 when the register is `2`, otherwise kWh. The tested heat pump
has `1` and kWh, so the MWh case is not verified.

Environmental energy in the history is exactly heat minus electricity. The total counter `1644i`/`1645i` is about
10 % higher on the tested heat pump; the reason is unknown.

## Operating data

| Register | Meaning | Unit | Known from |
|---|---|---|---|
| `1301a` | Outdoor temperature | °C | wiki |
| `1300a` / `1294a` | Flow / return temperature | °C | wiki |
| `1305a` | Hot water temperature | °C | wiki |
| `1620i` / `1621i` | Heating circuit 1, target / actual | 0.1 °C | app; the wiki lists `1620a` as return target |
| `556a` | Pressure of the heating system | bar | app |
| `1472i` | Flow rate | l/h | app |
| `2666i` / `2668i` | Heat output / electrical power | 10 W | app |
| `2667i` | Cooling output, probably the power taken from the environment | 10 W | app |
| `1550i` / `1556i` | Inverter: compressor frequency / input power | Hz / W | app |
| `1660i` + `1661i` x 10000 | Heat, total | kWh | app |
| `1617i` | Compressor running time | h | app |
| `1491i` / `1492i` / `1493i` | Compressor starts: total / heating / hot water | | app |
| `1382i` | Second heat generator running time | h | wiki |
| `1978i` | Number of defrosts, goes up by one per defrost | | app, observed |

## State

| Register | Meaning | Known from |
|---|---|---|
| `1586i` | Status, `10` = defrost | wiki (codes) |
| `531i` | Fault, [codes](https://dimplex.atlassian.net/wiki/spaces/DW/pages/3455058597) | wiki |
| `532i` | Sensor fault, [codes](https://dimplex.atlassian.net/wiki/spaces/DW/pages/3455746049) | wiki |
| `533i` | Block reason, [codes](https://dimplex.atlassian.net/wiki/spaces/DW/pages/3455058260) | wiki |
| `1500d` / `1502d` | Compressor / fan running | wiki |
| `1512d` / `1516d` / `1517d` | Heating pump / additional pump / hot water pump running | wiki |
| `1504d` | Internal four-way valve | app |

## Refrigerant circuit

| Register | Meaning | Unit | Known from |
|---|---|---|---|
| `1280a` / `4865a` | High / low pressure | bar | app |
| `601a` | Evaporation temperature | °C | app |
| `696a` | Condensation temperature (calculated) | °C | app |
| `4866a` | Suction gas temperature | °C | app |
| `604a` | Superheat (suction gas minus evaporation) | K | app, observed |

## Settings

Do not write a register unless you know its setting from the display. The integration does not write the
heating curve, the hysteresis or the limit temperature.

| Register | Meaning | Known from |
|---|---|---|
| `714i` | Operating mode | wiki |
| `1042i` | Hot water setpoint, °C | wiki |
| `766i` | Heating curve end point, °C | wiki |
| `767i` | Heating curve shift, 0 to 38, `19` = no shift | wiki |
| `701a` | Heating hysteresis, K | wiki |
| `750i` | Second heat generator limit temperature, °C | wiki |
