import random
import scipy.integrate as spi

# --- ЗАВДАННЯ 1: Система видачі решти ---

def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            amount %= coin
            result[coin] = count
    return result

def find_min_coins(amount):
    coins = [1, 2, 5, 10, 25, 50]
    min_coins = [float('inf')] * (amount + 1)
    min_coins[0] = 0
    last_coin = [0] * (amount + 1)
    
    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and min_coins[i - coin] + 1 < min_coins[i]:
                min_coins[i] = min_coins[i - coin] + 1
                last_coin[i] = coin
                
    result = {}
    curr = amount
    while curr > 0:
        coin = last_coin[curr]
        result[coin] = result.get(coin, 0) + 1
        curr -= coin
    return result

# --- ЗАВДАННЯ 2: Метод Монте-Карло ---

def f(x):
    return x**2

def monte_carlo_integrate(func, a, b, num_points=1000000):
    x_min, x_max = a, b
    y_min, y_max = 0, func(b)
    count_under = 0
    for _ in range(num_points):
        x = random.uniform(x_min, x_max)
        y = random.uniform(y_min, y_max)
        if y <= func(x):
            count_under += 1
    return (count_under / num_points) * (x_max - x_min) * y_max

if __name__ == "__main__":
    # Тест Завдання 1
    amount = 113
    print(f"Сума {amount}:")
    print(f"Жадібний алгоритм: {find_coins_greedy(amount)}")
    print(f"Динамічне програмування: {find_min_coins(amount)}")
    
    # Тест Завдання 2
    a, b = 0, 2
    mc_val = monte_carlo_integrate(f, a, b)
    quad_val, _ = spi.quad(f, a, b)
    print(f"\nІнтеграл Монте-Карло: {mc_val}")
    print(f"Інтеграл SciPy (quad): {quad_val}")