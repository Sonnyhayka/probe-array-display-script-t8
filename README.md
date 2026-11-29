# SupRISE Langmuir Probe Array: Control and Display

A Qt app that reads a 5-probe Langmuir probe array through a LabJack T8, shows live IV curves, and saves each shot to disk. It also has a small scanner for an ADG726 multiplexer and some offline analysis scripts.

## Setup

You need Python 3.9+, the LabJack LJM driver installed, and the T8 plugged in over USB. The code opens the T8 with serial `480010850`, so change that in `src/LJ_DAQ.py`, `src/IODevice.py` and `src/mux_scan.py` if you use a different unit.

```bash
uv sync
```

## Run

```bash
uv run python main.py
```

Type the shunt resistance in ohms (default 50) and press **Change resistance**. Add a shot number (digits only, or leave it blank to use the next one) and a comment, then press **Start logging**. The right side shows all 5 probes together plus one plot per probe.

## Wiring

| LabJack input | Signal |
|---------------|--------|
| AIN0 | Sweep voltage (multiplied by 10.417) |
| AIN1 | Probe 3 current |
| AIN2 | Probe 4 current |
| AIN3 | Probe 1 current |
| AIN4 | Probe 2 current |
| AIN5 | Probe 5 current |

Probe 1 is the one closest to the LEMO connector. Current is the shunt voltage divided by the resistance you entered. All inputs use the +/-10 V range.

## Saved data

Each shot goes to `Data/SHOT_DATA/<shot>/` with a `settings.json` (date, time, resistance, comment, duration) and the raw LabJack CSVs in `RAW_DATA/`. A summary row is added to `Data/supRISEshots.xlsx`.

## MUX scanner

Scans the 16 channels of an ADG726 on its own (A0-A3 on FIO0-FIO3, EN FIO4, CSA FIO5, CSB FIO6, WR FIO7, DA on AIN0, DB on AIN1).

```bash
uv run python mux_scan.py --mode pc
uv run python mux_scan.py --mode scope --dwell 5
uv run python mux_scan.py --dry-run --channels 1,2,16
```

`--dry-run` runs without a LabJack. Use `--help` for all options. Ctrl+C stops it.

## Tests

```bash
uv run --with pytest pytest
```
