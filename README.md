# StupidAutoClicker

Lightweight Python auto-clicker with drift-compensated `time.perf_counter()` timing and global hotkeys.

## Features

- Accurate CPS scheduling using `perf_counter()`
- Global toggle (`SPACE`) and clean exit (`ESC`) via `pynput`
- Optional `--cps` CLI flag (falls back to interactive prompt)

## Quick Start

```bash
pip install -r requirements.txt
python clicker.py --cps 10
```

On macOS, grant **Accessibility** and **Input Monitoring** permissions to your terminal or IDE so global hotkeys work.

## Running Tests

```bash
python -m unittest discover -s tests
```
