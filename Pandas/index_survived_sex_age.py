import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

pd.set_option('display.max_columns', 12)
DATA_URL = '../data/'

df = pd.read_csv(DATA_URL + 'train.csv')

# 1. Создаем сводную таблицу с тремя параметрами.
# Создаем размер семьи
df['FamilySize'] = df['SibSp'] + df['Parch'] + 1

# Индекс — размер семьи, колонки — класс, а разделять будем по полу
pivot_data = df.pivot_table(
    index='FamilySize',
    columns=['Sex', 'Pclass'],
    values='Survived',
    aggfunc='mean'
)

# 2. Строим два графика рядом для сравнения
fig, axes = plt.subplots(1, 2, figsize=(16, 7), sharey=True)

# Тепловая карта для женщин
sns.heatmap(pivot_data['female'], annot=True, fmt=".0%", cmap='RdYlGn', ax=axes[0], cbar=False)
axes[0].set_title('ЖЕНЩИНЫ: Выживаемость по классам и семьям')

# Тепловая карта для мужчин
sns.heatmap(pivot_data['male'], annot=True, fmt=".0%", cmap='RdYlGn', ax=axes[1])
axes[1].set_title('МУЖЧИНЫ: Выживаемость по классам и семьям')

plt.tight_layout()
plt.show()
