# Практическая работа №2, Вариант 6
import pandas as pd
import numpy as np

# --- Подготовка данных ---
sales = pd.DataFrame({
    'OrderID': [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    'Product': ['Laptop', 'Phone', 'Tablet', 'Laptop', 'Phone',
                'Laptop', 'Tablet', 'Phone', 'Laptop', 'Tablet'],
    'Quantity': [1, 2, 1, 3, 1, 2, 1, 4, 1, 2],
    'Price': [50000, 30000, 20000, 50000, np.nan,
              50000, 20000, 30000, 50000, np.nan],
    'Region': ['Moscow', 'SPb', 'Kazan', 'Moscow', 'SPb',
               'Kazan', np.nan, 'SPb', 'Moscow', 'Kazan']
})

products = pd.DataFrame({
    'Product': ['Laptop', 'Phone', 'Tablet', 'Monitor'],
    'Category': ['Electronics', 'Electronics', 'Electronics', 'Accessories'],
    'Weight_kg': [2.5, 0.2, 0.5, 3.0]
})

# --- 1. Общая выручка по регионам ---
sales['Revenue'] = sales['Quantity'] * sales['Price']
print("1. Общая выручка по регионам:")
print(sales.groupby('Region')['Revenue'].sum())

# --- 2. Количество заказов для каждого продукта ---
print("\n2. Количество заказов для каждого продукта:")
print(sales.groupby('Product')['OrderID'].count())

# --- 3. Удалить столбцы с NaN ---
print("\n3. Таблица без столбцов, содержащих NaN:")
sales_no_nan_cols = sales.dropna(axis=1)
print(sales_no_nan_cols)

# --- 4. Переименовать столбцы ---
sales_renamed = sales.rename(columns={'OrderID': 'ID', 'Quantity': 'Qty'})
print("\n4. Таблица после переименования столбцов:")
print(sales_renamed)

# --- 5. Добавить новую строку ---
new_row = pd.DataFrame({
    'OrderID': [111], 'Product': ['Monitor'], 'Quantity': [1],
    'Price': [15000], 'Region': ['Moscow'],
    'Revenue': [15000]
})
sales_extended = pd.concat([sales, new_row], ignore_index=True)
print("\n5. Таблица sales с добавленной строкой:")
print(sales_extended)
