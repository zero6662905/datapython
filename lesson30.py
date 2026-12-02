#Завдання 1
import numpy as np
import pandas as pd
import plotly.graph_objects as go

np.random.seed(42)
n = 100

data = {
    "Feature1": np.random.rand(n) * 10,
    "Feature2": np.random.rand(n) * 10,
    "Feature3": np.random.rand(n) * 10,
    "Category": np.random.choice(["A", "B", "C"], n)
}

df = pd.DataFrame(data)
print(df.head())

colors = {
    "A": "red",
    "B": "green",
    "C": "blue"
}

fig = go.Figure()

for category in ["A", "B", "C"]:
    subset = df[df["Category"] == category]
    fig.add_trace(go.Scatter3d(
        x=subset["Feature1"],
        y=subset["Feature2"],
        z=subset["Feature3"],
        mode="markers",
        name=f"Category {category}",
        marker=dict(size=5, color=colors[category]
        )
    ))

fig.update_layout(
    title="3D Scatter Plot за категоріями",
    scene=dict(
        xaxis_title="Feature1",
        yaxis_title="Feature2",
        zaxis_title="Feature3"
    )
)

fig.show()

#Завдання 2

n = 1000
x = np.random.rand(n) * 10
y = np.random.rand(n) * 10
z = np.random.rand(n) * 10

bins = 10

hist, edges = np.histogramdd(
    np.column_stack((x, y, z)),
    bins=bins,
    range=((0, 10), (0, 10), (0, 10))
)

centers = [(e[:-1] + e[1:]) / 2 for e in edges]
X, Y, Z = np.meshgrid(*centers, indexing="ij")

fig = go.Figure(data=go.Volume(
    x=X.flatten(),
    y=Y.flatten(),
    z=Z.flatten(),
    value=hist.flatten(),
    isomin=1,
    isomax=float(hist.max()),
    opacity=0.1,
    surface_count=15,
    colorscale="Blues",
    colorbar=dict(title="Інтенсивність")
))

fig.update_layout(
    title="3D-візуалізація інтенсивності випадкових даних",
    scene=dict(
        xaxis_title="X",
        yaxis_title="Y",
        zaxis_title="Z"
    )
)

fig.show()

