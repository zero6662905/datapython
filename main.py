import pandas as pd

# Наприклад "text.csv"
df = pd.read_csv("text.csv")

# Приклад: подвоюємо значення колонки "value"
df["double_value"] = df["value"] * 2

df.to_parquet("output.parquet", index=False)

print("ETL виконано успішно!")