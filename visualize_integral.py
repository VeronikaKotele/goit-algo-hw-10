import matplotlib.pyplot as plt
import numpy as np

# Визначте функцію, яку потрібно інтегрувати, наприклад, function(x) = x^2
SQUARE_FUNC = lambda x: x ** 2

def visualize_integral(function=SQUARE_FUNC, min_bound=0, max_bound=2):
    # function - Визначення функції та межі інтегрування
    # min_bound - Нижня межа
    # max_bound - Верхня межа

    # Створення діапазону значень для x
    x = np.linspace(min_bound - 0.5, max_bound + 0.5, (max_bound - min_bound) * 200)
    y = function(x)

    # Створення графіка
    fig, ax = plt.subplots()

    # Малювання функції
    ax.plot(x, y, 'r', linewidth=2)

    # Заповнення області під кривою
    ix = np.linspace(min_bound, max_bound)
    iy = function(ix)
    ax.fill_between(ix, iy, color='gray', alpha=0.3)

    # Налаштування графіка
    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel('x')
    ax.set_ylabel('function(x)')

    # Додавання меж інтегрування та назви графіка
    ax.axvline(x=min_bound, color='gray', linestyle='--')
    ax.axvline(x=max_bound, color='gray', linestyle='--')
    ax.set_title('Графік інтегрування function(x) = x^2 від ' + str(min_bound) + ' до ' + str(max_bound))
    plt.grid()
    plt.show()
