import pandas as pd

df_a = pd.DataFrame({
    'EmployeeID': [1, 2, 3],
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Department': ['HR', 'Engineering', 'Marketing']
})

df_b = pd.DataFrame({
    'EmployeeID': [4, 5],
    'Name': ['David', 'Eva'],
    'Department': ['Finance', 'IT']
})

df_a_reset = df_a.reset_index(drop=True)
df_b_reset = df_b.reset_index(drop=True)

result = pd.concat(
    [df_a_reset, df_b_reset],
    keys=['Group_A', 'Group_B']
)

print(result)