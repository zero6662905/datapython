import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset('tips')

plt.figure(figsize=(8, 5))

# Гістограма
sns.histplot(
    df['total_bill'],
    bins=20,
    stat='density',
    color='brown',
    alpha=0.7
)

# KDE
sns.kdeplot(
    df['total_bill'],
    color='brown',
    linewidth=3
)

plt.title('Розподіл Суми Рахунку з Налаштуваннями Графіка')
plt.xlabel('Сума Рахунку (USD)')
plt.ylabel('Щільність Ймовірності')

plt.show()