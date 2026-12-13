import datetime
import csv


def parse_date(raw: str) -> str | None:
    formats: tuple[str, ...] = (
        "%d.%m.%Y",
        "%Y-%m-%d",
        "%Y/%m/%d",
        "%d/%m/%Y"
    )
    for date in formats:
        try:
            parsed: datetime.datetime = datetime.datetime.strptime(raw, date)
            return datetime.datetime.strftime(parsed, "%Y-%m-%d")
        except ValueError:
            continue
    return None


def parse_number(raw: str) -> float | None:
    if raw == "":
        return None
    try:
        replaced: str = raw.replace(" ", "").replace(",", ".")
        parsed: float = float(replaced)
        return parsed
    except ValueError:
        return None


def calculate_average(numbers: list[float]) -> float | None:
    if not numbers:
        return None
    parsed: float = sum(numbers) / len(numbers)
    return parsed


def parser(file: str) -> None:
    with open(file, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        already_in: set[tuple[str, ...]] = set()
        quantities: list[float] = []
        order_amounts: list[float] = []
        orders: list[dict[str, str | float | None]] = []
        for row in reader:
            (
                order_id,
                order_date,
                product_category,
                raw_quantity,
                raw_order_amount,
                city,
            ) = row
            parsed_order_date: str | None = parse_date(order_date)
            order_amount: float | None = parse_number(raw_order_amount)
            quantity: float | None = parse_number(raw_quantity)
            row_tuple: tuple[str, ...] = tuple(row)
            if row_tuple in already_in:
                continue
            order: dict[str, str | float | None] = {
                "order_id": order_id,
                "order_date": parsed_order_date,
                "product_category": product_category,
                "quantity": quantity,
                "order_amount": order_amount,
                "city": city
            }
            orders.append(order)
            already_in.add(row_tuple)
            if quantity is not None:
                quantities.append(quantity)
            if order_amount is not None:
                order_amounts.append(order_amount)
        average_quantities: float | None = calculate_average(quantities)
        average_amounts: float | None = calculate_average(order_amounts)
        for order in orders:
            if not order["product_category"]:
                order["product_category"] = "Не указано"
            if not order["city"]:
                order["city"] = "Не указано"
            if order["quantity"] is None:
                order["quantity"] = average_quantities
            if order["order_amount"] is None:
                order["order_amount"] = average_amounts
        with open("orders_clean.csv", "w", encoding="utf-8", newline="") as f:
            headers = [
                "order_id",
                "order_date",
                "product_category",
                "quantity",
                "order_amount",
                "city"
            ]
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(orders)


if __name__ == "__main__":
    parser("orders_raw.csv")
