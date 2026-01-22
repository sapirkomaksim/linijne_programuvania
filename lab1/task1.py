import numpy as np
from scipy.optimize import linprog

c = [-5, -7] 

A = [
    [2, 3]  
]

b = [40]    

x0_bounds = (0, None)
x1_bounds = (0, None)
result = linprog(c, A_ub=A, b_ub=b, bounds=[x0_bounds, x1_bounds], method='highs')


if result.success:
    print("Результати оптимізації")
    print(f"Статус: {result.message}")
    print(f"Виробляти продукції A: {result.x[0]:.2f} шт.")
    print(f"Виробляти продукції B: {result.x[1]:.2f} шт.")
    max_profit = -result.fun
    print(f"Максимальний прибуток: {max_profit:.2f} грн")
else:
    print("Не вдалося знайти рішення.")