import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

def simulate_and_analyze(num_simulations, t_values, alpha, beta):
    """
    Симуляція, візуалізація та аналіз розподілу ціни для різних t.
    """
    for t in t_values:
        # Симуляція для заданого t
        final_prices = np.sum(np.random.gamma(alpha, beta, size=(num_simulations, t)), axis=1)

        # Побудова гістограми
        plt.figure(figsize=(10, 6))
        plt.hist(final_prices, bins=20, density=True, color='lightgreen', edgecolor='black', alpha=0.7)
        plt.title(f'Розподіл ціни акцій для t = {t} (n = {num_simulations})', fontsize=16)
        plt.xlabel('Кінцева ціна акції', fontsize=12)
        plt.ylabel('Щільність імовірності', fontsize=12)
        plt.grid(axis='y', alpha=0.75)
        plt.show()

        # Перевірка на нормальність за критерієм Шапіро-Вілка
        shapiro_test = stats.shapiro(final_prices)
        print(f"t = {t}: Тест Шапіро-Вілка -> Статистика: {shapiro_test.statistic:.4f}, P-значення: {shapiro_test.pvalue:.4f}\n")

# Параметри симуляції
num_simulations = 100
alpha = 0.3
beta = 1.1
t_values = range(2, 61, 2)

# Запуск симуляції та аналізу
simulate_and_analyze(num_simulations, t_values, alpha, beta)