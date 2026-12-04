# ПРАКТИЧЕСКАЯ РАБОТА №8

print("\n" + "="*50)
print("ПРАКТИЧЕСКАЯ РАБОТА №8")
print("="*50)

print("\n" + "="*50)
print("ЗАДАНИЕ 1: Heatmap корреляций числовых признаков")
print("="*50)

numeric_cols = ["price", "quantity", "revenue"]
corr = df_orders[numeric_cols].corr()
print("Матрица корреляций:")
print(corr.round(3))

plt.figure(figsize=(8, 6))
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".3f", vmin=-1, vmax=1)
plt.title("Матрица корреляций")
plt.show()


print("\n" + "="*50)
print("ЗАДАНИЕ 2: Поиск самой сильной связи")
print("="*50)

corr_no_diag = corr.where(~np.eye(corr.shape[0], dtype=bool))
strongest = corr_no_diag.abs().stack().idxmax()
strongest_value = corr_no_diag.stack()[strongest]

print(f"Самая сильная связь: {strongest[0]} ↔ {strongest[1]}")
print(f"Коэффициент корреляции: {strongest_value:.3f}")


print("\n" + "="*50)
print("ЗАДАНИЕ 3: Scatter plot для самой сильной пары")
print("="*50)

x_col, y_col = strongest
sns.scatterplot(data=df_orders, x=x_col, y=y_col, alpha=0.5)
plt.title(f"Зависимость {y_col} от {x_col} (r = {strongest_value:.3f})")
plt.xlabel(x_col)
plt.ylabel(y_col)
plt.show()


print("\n" + "="*50)
print("ЗАДАНИЕ 4: Проверка на выбросы (метод IQR)")
print("="*50)

for col in [x_col, y_col]:
    q1, q3 = df_orders[col].quantile([0.25, 0.75])
    iqr = q3 - q1
    outliers = df_orders[(df_orders[col] < q1 - 1.5*iqr) | (df_orders[col] > q3 + 1.5*iqr)]
    print(f"{col}: выбросов = {len(outliers)} ({100*len(outliers)/len(df_orders):.2f}%)")

# Визуализация выбросов
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
sns.boxplot(x=df_orders[x_col], ax=axes[0])
axes[0].set_title(f"Boxplot {x_col}")
sns.boxplot(x=df_orders[y_col], ax=axes[1])
axes[1].set_title(f"Boxplot {y_col}")
plt.tight_layout()
plt.show()


print("\n" + "="*50)
print("ЗАДАНИЕ 5: Формулировка аналитического вывода")
print("="*50)

print(f"Наблюдение: Самая сильная связь — между {strongest[0]} и {strongest[1]} (r = {strongest_value:.3f}).")
print("Интерпретация: Выручка напрямую зависит от цены и количества. Выбросы — это либо оптовые закупки, либо дорогие товары.")
print("Следствие: При анализе средних значений нужно учитывать выбросы (лучше смотреть медиану), а также проверить их на ошибки ввода.")
