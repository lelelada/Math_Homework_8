import numpy as np
import matplotlib.pyplot as plt

def simulate_stock_price(num_simulations, num_steps):
    """
    Симуляція випадкового блукання ціни акції.
    """
    final_prices = []
    for _ in range(num_simulations):
        path = np.random.choice([2, -1], size=num_steps, p=[0.5, 0.5])
        final_price = np.sum(path)
        final_prices.append(final_price)
    return np.array(final_prices)

def plot_histogram(data, title):
    """
    Побудова гістограми розподілу цін.
    """
    plt.figure(figsize=(8, 6))
    plt.hist(data, bins=np.arange(np.min(data) - 0.5, np.max(data) + 1.5), rwidth=0.8, density=True, color='skyblue', edgecolor='black')
    plt.title(title)
    plt.xlabel("Ціна акції")
    plt.ylabel("Частота")
    plt.grid(axis='y', alpha=0.75)
    plt.xticks(np.arange(np.min(data), np.max(data) + 1))
    plt.show()

# Параметри симуляції
num_steps = 3

# Симуляція та візуалізація для різної кількості випробувань
simulations = [10, 100, 1000, 10000]

for n in simulations:
    prices = simulate_stock_price(n, num_steps)
    average_price = np.mean(prices)
    print(f"Кількість симуляцій: {n}")
    print(f"Середня ціна акції: {average_price:.4f}")
    plot_histogram(prices, f"Розподіл ціни акцій після 3 кроків ({n} симуляцій)")