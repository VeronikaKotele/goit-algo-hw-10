from visualize_integral import visualize_integral
import scipy.integrate as spi
import numpy as np
from typing import Callable

def monte_carlo_integration(function: Callable[[float], float], min_bound: float, max_bound: float, num_samples=10000):
    # function - Визначення функції та межі інтегрування
    # min_bound - Нижня межа
    # max_bound - Верхня межа

    # Генерація випадкових точок
    x_random = np.random.uniform(min_bound, max_bound, num_samples)
    y_random = function(x_random)

    # Обчислення середнього значення функції
    average_value = np.mean(y_random)

    # Обчислення площі прямокутника
    area = (max_bound - min_bound) * average_value

    return area

def monte_carlo_for_random_shape(is_inside: Callable[[float, float], bool], x_min, x_max, y_min, y_max, num_samples=10000):
    # is_inside - Визначення межі фігури
    # x_min, x_max - Межі по осі x
    # y_min, y_max - Межі по осі y

    # Генерація випадкових точок
    x_random = np.random.uniform(x_min, x_max, num_samples)
    y_random = np.random.uniform(y_min, y_max, num_samples)

    # Підрахунок кількості точок всередині фігури
    points_inside = np.sum(is_inside(x_random, y_random))

    # Обчислення площі прямокутника
    rectangle_area = (x_max - x_min) * (y_max - y_min)

    # Обчислення площі фігури
    area_of_shape = (points_inside / num_samples) * rectangle_area

    return area_of_shape

def get_diff(exact_value: float, monte_carlo_value: float):
    return abs(exact_value - monte_carlo_value)

if __name__ == "__main__":
    samples = input("Enter number of samples for Monte Carlo integration (default 10000): ")
    if not samples.isdigit():
        samples = 10000
    else:
        samples = int(samples)

    print("\nCalculating function integral value using Monte Carlo method.")
    square_function = lambda x: x ** 2
    visualize_integral(square_function, 0, 2)
    exact_result, error = spi.quad(square_function, 0, 2)
    monte_carlo_result = monte_carlo_integration(square_function, 0, 2, samples)
    print(f"Exact result: {exact_result}, Monte Carlo result: {monte_carlo_result}. Diff: {get_diff(exact_result, monte_carlo_result)}")

    print("\nCalculating under-integral areas using Monte Carlo method for random shapes.")
    monte_carlo_circle_area = monte_carlo_for_random_shape(lambda x, y: y <= square_function(x), 0, 2, 0, 4, samples)
    print(f"Exact result: {exact_result}, Monte Carlo result: {monte_carlo_circle_area}. Diff: {get_diff(exact_result, monte_carlo_circle_area)}")
    # Приклад для випадкової фігури - Коло з центром у (0,0) та радіусом 1
    print("\nCalculating area of a circle with radius 1 using Monte Carlo method for random shapes.")
    exact_circle_area = np.pi * (1 ** 2)  # Площа кола = pi * r^2
    def is_inside_circle(x, y):
        circle_radius = 1
        current_radius = np.sqrt(x**2 + y**2)
        return current_radius <= circle_radius
    monte_carlo_circle_area = monte_carlo_for_random_shape(is_inside_circle, -1, 1, -1, 1, samples)
    print(f"Exact shape result: {exact_circle_area}, Monte Carlo shape result: {monte_carlo_circle_area}. Diff: {get_diff(exact_circle_area, monte_carlo_circle_area)}")