import pandas as pd

total_sum = 0
total_count = 0

for chunk in pd.read_csv("homework.csv", chunksize=10000):
    total_sum += chunk["score"].sum()
    total_count += chunk["score"].count()

average_score = total_sum / total_count

print("Середня оцінка:", average_score)