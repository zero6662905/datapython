model_A = {
    "MSE": 50,
    "RMSE": 7.07,
    "MAE": 5,
    "R2": 0.85
}

model_B = {
    "MSE": 80,
    "RMSE": 8.94,
    "MAE": 6,
    "R2": 0.78
}

print("Порівняння моделей A та B:\n")

for metric in model_A:
    print(f"{metric}: Модель A = {model_A[metric]}, "
          f"Модель B = {model_B[metric]}")

print("\nРезультати порівняння:")

for metric in ["MSE", "RMSE", "MAE"]:
    if model_A[metric] < model_B[metric]:
        print(f"{metric}: краща модель A")

if model_A["R2"] > model_B["R2"]:
    print("R2: краща модель A")

print("\nВисновок: модель A є кращою за всіма метриками.")
