# BOM Merger for LCSC / JLCPCB

This Python script merges multiple BOM (`.xlsx`) files from a directory into a single, ready-to-upload BOM for **LCSC** or **JLCPCB**.  
It supports scaling quantities when producing multiple PCBs of each design.

## Features

- Reads multiple `.xlsx` BOM files with JLCPCB/LCSC column format.
- Combines all parts into a single BOM.
- Groups by **Supplier Part** (LCSC `Cxxxxxx` number) and:
  - **Sums quantities**.
  - **Merges designators** (removing duplicates).
  - Keeps other metadata (Comment, Footprint, Value, Manufacturer, etc.) from the first occurrence.
- Interactive quantity multiplier:
  - **Mode A:** 1 of each BOM.
  - **Mode B:** All BOMs multiplied by the same number.
  - **Mode C:** Custom multiplier for each BOM.

## Requirements

- Python 3.8+
- Install dependencies:
  ```bash
  pip install pandas openpyxl
  ```
