import pandas as pd
import argparse


def pandas_parser(file: str, output: str) -> None:
    # импорт исходной таблицы
    df = pd.read_csv(file, dtype={"Order ID": str, "Order Amount": str})
    # удаление дубликатов
    df = df.drop_duplicates()
    # приведение значений в столбце Order Date к единому формату даты
    df["Order Date"] = pd.to_datetime(
        df["Order Date"],
        format="mixed",
        dayfirst=True
        )
    # замена пустых ячеек в столбце Product Category "Не указано"
    df["Product Category"] = df["Product Category"].fillna(
        "Не указано"
    )
    # замена пустых ячеек в столбце City "Не указано"
    df["City"] = df["City"].fillna("Не указано")
    # приведение значений в столбце Order Amount к единому формату числа с
    #  плавающей точкой
    df["Order Amount"] = pd.to_numeric(
        df["Order Amount"].str.replace(" ", "").str.replace(",", ".")
        )
    # вычисление среднего значения столбца Order Amount
    mean_amount: float = df["Order Amount"].mean()
    # замена пустых ячеек столбца Order Amount на среднее значение столбца
    df["Order Amount"] = df["Order Amount"].fillna(mean_amount)
    # вычисление среднего значения столбца Quantity
    mean_quantity: float = df["Quantity"].mean()
    # замена пустых ячеек столбца Quantity на среднее значение столбца
    df["Quantity"] = df["Quantity"].fillna(mean_quantity)
    # форматирование названий столбцов
    df.columns = df.columns.str.replace(" ", "_").str.lower()
    # экспорт результата
    df.to_csv(output, index=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="CSV-парсер"
    )
    parser.add_argument(
        "filename",
        help="Вход(Название необработанного файла)"
        )
    parser.add_argument("output", help="Выход(Обработанный файл)")
    args = parser.parse_args()
    pandas_parser(args.filename, args.output)
