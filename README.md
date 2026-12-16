# CSV Data Cleaner

Two Python scripts clean the same [synthetic store export](orders_raw.csv). Both produce 12 orders from 14 input rows and preserve leading zeros in order IDs.

| Implementation | Dependency | Output |
| --- | --- | --- |
| [Standard library](clean_orders.py) | Python 3.10+ | [orders_clean.csv](orders_clean.csv) |
| [pandas](clear_orders_pandas.py) | Tested with Python 3.13 and pandas 3.1.2 | `pandas_orders_clean.csv` |

## Run

Run the examples from the repository root. Both examples read `orders_raw.csv` and overwrite their respective output files if they exist.

### Standard library

```bash
python clean_orders.py
```

### pandas

With [uv](https://docs.astral.sh/uv/), run the script with its dependency in an isolated environment.

```bash
uv run --python 3.13 --with pandas==3.1.2 python clear_orders_pandas.py orders_raw.csv pandas_orders_clean.csv
```

If your active Python environment already includes pandas, run the script directly.

```bash
python clear_orders_pandas.py orders_raw.csv pandas_orders_clean.csv
```

Pass the input path first and the output path second. Use different paths to preserve the original file. The script creates the output file if needed. Run `python clear_orders_pandas.py --help` for usage.

## Cleaning rules and sample results

| Rule | Result on the sample |
| --- | --- |
| Remove duplicate rows across all six fields, keeping the first occurrence | Two duplicates removed. Both distinct orders with ID `00041` retained |
| Format dates as `YYYY-MM-DD` | All 12 calendar dates preserved in input order |
| Fill missing quantities with the mean quantity | Two cells filled with 3.0 |
| Normalize spaces and decimal commas in amounts, then fill missing amounts with the mean | Two cells filled with 1373.6 |
| Label missing categories and cities without guessing their values | Four cells filled with `Не указано` (unspecified) |

Each mean uses the ten available values in its column after deduplication. The output contains six columns and no extra index.

```csv
order_id,order_date,product_category,quantity,order_amount,city
```

## Verify

Run the standard-library tests with `python -m unittest -v`. They cover dates, numbers, averages and a temporary CSV export.

After running both scripts, compare the two exports with Git. No output and exit code 0 indicate a match.

```bash
git diff --no-index -- orders_clean.csv pandas_orders_clean.csv
```

## Input and limits

Use a UTF-8 CSV with comma separators and this header.

```csv
Order ID,Order Date,Product Category,Quantity,Order Amount,City
```

- Import IDs as text in spreadsheet tools to preserve leading zeros.
- The sample contains `YYYY-MM-DD`, `DD.MM.YYYY`, `YYYY/MM/DD` and `DD/MM/YYYY`. The standard-library script leaves invalid dates blank. The pandas script uses mixed-format parsing with a day-first preference and can raise an error on invalid dates.
- The standard-library script treats unparseable numbers as missing. A numeric column with no valid values stays empty.
- The pandas script expects numeric quantities. It reads amounts as text even when every value looks numeric, then removes spaces and replaces decimal commas with periods before converting to numbers.
- Both scripts use floating-point amounts for data preparation. Rounding for financial accounting is outside the scope of this example.

## Project context

The author implemented both scripts with AI-assisted guidance and review. Codex prepared the documentation and the standard-library regression tests.
