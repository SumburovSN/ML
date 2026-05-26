import pandas as pd

# pd.describe_option("display.max")
pd.set_option('display.max_columns', 12)
DATA_URL = '../data/'

df = pd.read_csv(DATA_URL + 'train.csv')
print('Head')
print(df.head())
print('Shape')
print(df.shape)
print('Index')
print(df.columns)

# df['Survived'] = df['Survived'].astype('bool')
# print('Survived')
# print(df.describe(include=['bool']))
# print(df.info())
# print(df.iloc[0:20, 6:9])

print('Unique values')
# # Находим названия столбцов, где количество уникальных значений < 3
# cols_to_keep = df.columns[df.nunique() < 3]
# # Создаем новый DataFrame только с этими столбцами
# filtered_df = df[cols_to_keep]
# print(filtered_df)
print(df.loc[:, df.nunique() < 3])

print('Value counts')
print(df['Survived'].value_counts())
print(df['Sex'].value_counts())
print(df['Survived'].value_counts(normalize=True))
print(df['Sex'].value_counts(normalize=True))

# print('Unique values')
# print(df.nunique())
# for column in df.columns:
#     if df[column].describe().unique < 3:
#         print(df[column].describe().T)
print()
print('ISNULL')
print(df.isnull().sum())
print('NOT NUMBERS')
print(df.describe(exclude=['number']))
print()
print('NUMBERS')
print(df.describe(include=['number'], percentiles=[.45, .55]))
print()
print('SORTING')
print(df.sort_values(by="Name", ascending=True).head(20))

print()
print('NUMBERS - SURVIVED == 1')
print(df.select_dtypes(include=['number'])[df['Survived'] == 1].mean())

print()
print('SURVIVED == 1 - FARE')
print(df[df['Survived'] == 1]['Fare'].max())