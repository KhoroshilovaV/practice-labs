# Практическая работа №1, Вариант 6
import pandas as pd
import numpy as np

# Создание DataFrame
data = {
    'ID': range(1, 11),
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva',
             'Frank', 'Grace', 'Helen', 'Ivan', 'Julia'],
    'Age': [23, 35, 29, 40, 28, 45, 32, 27, 38, 31],
    'City': ['Moscow', 'SPb', 'Moscow', 'Kazan', 'SPb',
             'Moscow', 'SPb', 'Kazan', 'Moscow', 'SPb'],
    'Salary': [50000, 70000, 60000, 80000, 55000,
               90000, 65000, 58000, 75000, 62000]
}
df = pd.DataFrame(data)
print("Исходный DataFrame:")
print(df)

print("\n1. Статистическая сводка (.describe()):")
print(df.describe())

print("\n2. Строки 3-7 (через .iloc[]):")
print(df.iloc[3:8])

print("\n3. Строки, где Name начинается с 'A' или 'E':")
print(df[df['Name'].str.startswith(('A', 'E'))])

print("\n4. Стандартное отклонение Age:")
print(df['Age'].std())

print("\n5. Нормализация Salary:")
df['Salary_normalized'] = (df['Salary'] - df['Salary'].min()) / (df['Salary'].max() - df['Salary'].min())
print(df[['Name', 'Salary', 'Salary_normalized']])
