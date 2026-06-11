import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('tips')

sns.displot(
    data=df,
    x='total_bill',
    hue='smoker',
    bins=20,
    kde=True,
    stat='density',
    common_norm=False,
    height=5,
    aspect=1.5
)

plt.title('Розподіл Суми Рахунку за Категорією Курців')
plt.xlabel('Сума Рахунку (USD)')
plt.ylabel('Щільність Ймовірності')
plt.show()