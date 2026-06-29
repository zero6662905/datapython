import pandas as pd
import time

dtypes = {
    "Price": "float32",
    "Quantity": "int16",
    "Category": "category"
}

start = time.time()
df_opt = pd.read_csv("homework.csv", dtype=dtypes)
end = time.time()

print("Час завантаження:", end - start)
print("Пам'ять:")
print(df_opt.memory_usage(deep=True).sum() / 1024**2, "MB")