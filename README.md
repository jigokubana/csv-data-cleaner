# CSV Data Cleaner

A Python utility for cleaning a six-column export of store orders. It uses the standard library and includes a synthetic dataset with a reproducible result.

[Raw orders](orders_raw.csv) · [Clean orders](orders_clean.csv) · [Implementation](clean_orders.py)

## Run

Use Python 3.10 or later. Run from the repository root.

```bash
python clean_orders.py
python -m unittest -v
```

The script reads `orders_raw.csv` and overwrites `orders_clean.csv` in the current directory. The tests run the export in a temporary directory.

## Sample results

| Check | Result |
| --- | --- |
| Input → output | 14 → 12 rows |
| Full row duplicates removed | 2 |
| Distinct orders marked `00041` | Both retained |
| Empty quantities | 2 filled with 3.0 |
| Empty amounts | 2 filled with 1373.6 |
| Missing categories and cities | 4 fields marked `Не указано` (unspecified) |

Duplicates are compared across all six original fields. The first occurrence keeps its position. Each numeric mean uses the ten available values in its own column after deduplication. Missing text is labelled explicitly to avoid assigning an invented category or city.

## Input and limits

Use UTF-8, comma separators and a header. Columns must appear in this order.

`Order ID,Order Date,Product Category,Quantity,Order Amount,City`

- IDs remain strings. Import them as text in other tools to preserve leading zeros.
- Dates accept YYYY-MM-DD, DD.MM.YYYY, YYYY/MM/DD and DD/MM/YYYY. Invalid dates produce an empty field.
- Numbers accept spaces as thousands separators and a comma or period as the decimal separator. Unparseable numbers follow the missing-value rule. An entirely empty numeric column stays empty.
- Amounts use floating-point arithmetic. This example targets data preparation rather than accounting.

## Project context

Training project using synthetic data. The author implemented the cleaner with AI-assisted guidance and review. Codex prepared the documentation and regression tests.
