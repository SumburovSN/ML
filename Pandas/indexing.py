import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

pd.set_option('display.max_columns', 12)
DATA_URL = '../data/'

df = pd.read_csv(DATA_URL + 'train.csv')

print(df.info())

print(df['Sex'].describe())

print(df[df['Survived'] == 1]['Pclass'])

survivors_by_class = df[df['Survived'] == 1].groupby('Pclass')['Survived'].count()
print(survivors_by_class)

survival_rate = df.groupby('Pclass')['Survived'].mean()
print(survival_rate)

full_stats = df.groupby('Pclass')['Survived'].value_counts().unstack()
print(full_stats)

# 1. Создаем группы и даем им названия
bins = [0, 12, 18, 35, 60, 100]
labels = ['Дети', 'Подростки', 'Молодежь', 'Взрослые', 'Пожилые']

# 2. Добавляем новую колонку с возрастной группой
df['AgeGroup'] = pd.cut(df['Age'], bins=bins, labels=labels)
# print(df['AgeGroup'].describe())

# 3. Считаем процент выживших в каждой группе
age_survival = df.groupby('AgeGroup')['Survived'].mean()
print(age_survival)

sex_stats = df.groupby('Sex')['Survived'].value_counts().unstack()
print(sex_stats)

sex_survival_rate = df.groupby('Sex')['Survived'].mean()
print(sex_survival_rate)

# 1. Заполняем пропуски в возрасте (если они есть), чтобы не потерять данные
df['Age'] = df['Age'].fillna(df['Age'].median())

# 2. Определяем границы и названия групп
bins = [0, 12, 18, 35, 60, 100]
labels = ['Дети', 'Подростки', 'Молодежь', 'Взрослые', 'Пожилые']

# 3. Создаем новую колонку
df['AgeGroup'] = pd.cut(df['Age'], bins=bins, labels=labels)

# 4. Считаем % выживших (mean) и общее количество (count)
age_stats = df.groupby('AgeGroup')['Survived'].agg(['mean', 'count'])

# Для красоты переименуем колонку mean в Процент_выживших
age_stats['mean'] = (age_stats['mean'] * 100).round(1)
print(age_stats.rename(columns={'mean': '% выживших', 'count': 'Всего чел.'}))

# Группируем по классу и возрастной группе, считаем среднее выживание
double_stats = df.groupby(['Pclass', 'AgeGroup'])['Survived'].mean().unstack()

# Переводим в проценты и округляем для наглядности
double_stats = (double_stats * 100).round(1)

print("Процент выживших по классам и возрастам:")
print(double_stats)

sns.heatmap(double_stats, annot=True, cmap="YlGnBu")
plt.show()

print("")
print("В зависимости от порта:")
embarked_stats = df.groupby('Embarked')['Survived'].mean()
print(embarked_stats)

# Создаем размер семьи
df['FamilySize'] = df['SibSp'] + df['Parch'] + 1

# Смотрим шансы на выживание
family_stats = df.groupby('FamilySize')['Survived'].mean()
print("")
print("В зависимости от размера семьи:")
print(family_stats)

# Разбиваем на 4 равные по количеству группы: "Бедные", "Средние", "Выше средних", "Богатые"
df['FareGroup'] = pd.qcut(df['Fare'], 4)
fare_stats = df.groupby('FareGroup')['Survived'].mean()
print("")
print("В зависимости от цены билета:")
print(fare_stats)

# 1. Создаем колонку размера семьи (если еще не создали)
df['FamilySize'] = df['SibSp'] + df['Parch'] + 1

# 2. Делаем сводную таблицу: Класс против Размера семьи
# Используем mean, чтобы получить вероятность выживания
family_class_pivot = df.pivot_table(
    index='FamilySize',
    columns='Pclass',
    values='Survived',
    aggfunc='mean'
)

# 3. Для наглядности умножим на 100 и округлим
print((family_class_pivot * 100).round(1))

# 1. Подготавливаем данные (сводная таблица из предыдущего шага)
family_class_pivot = df.pivot_table(index='FamilySize', columns='Pclass', values='Survived', aggfunc='mean')

# 2. Строим Heatmap
plt.figure(figsize=(10, 6))
sns.heatmap(family_class_pivot, annot=True, fmt=".0%", cmap='RdYlGn', center=0.5)

# 3. Добавляем заголовки
plt.title('Шансы на выживание: Класс vs Размер семьи')
plt.xlabel('Класс пассажира (Pclass)')
plt.ylabel('Размер семьи (FamilySize)')
plt.show()