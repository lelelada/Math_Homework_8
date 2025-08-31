import numpy as np
import matplotlib.pyplot as plt

# Параметри гамма-розподілу
alpha = 0.3
beta = 1.1

# Генерація великої вибірки x для візуалізації
sample_size = 100000
x_values = np.random.gamma(alpha, beta, sample_size)

# Побудова гістограми
plt.figure(figsize=(10, 6))
plt.hist(x_values, bins=100, density=True, color='skyblue', edgecolor='black', alpha=0.7)
plt.title('Розподіл випадкової величини x ∼ Γ(0.3, 1.1)', fontsize=16)
plt.xlabel('Значення x', fontsize=12)
plt.ylabel('Щільність імовірності', fontsize=12)
plt.grid(axis='y', alpha=0.75)
plt.show()