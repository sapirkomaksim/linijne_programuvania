from scipy.optimize import linprog

c = [8, 6, 10, 9, 12, 7]

A_ub = [
    [1, 1, 1, 0, 0, 0], # S1
    [0, 0, 0, 1, 1, 1]  # S2
]
b_ub = [50, 60]

A_eq = [
    [1, 0, 0, 1, 0, 0], # M1
    [0, 1, 0, 0, 1, 0], # M2
    [0, 0, 1, 0, 0, 1]  # M3
]
b_eq = [30, 40, 40]

bounds = [(0, None)] * 6

res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')

print("Оптимальний план перевезень")
print(f"S1 -> M1: {res.x[0]} од.")
print(f"S1 -> M2: {res.x[1]} од.")
print(f"S1 -> M3: {res.x[2]} од.")
print(f"S2 -> M1: {res.x[3]} од.")
print(f"S2 -> M2: {res.x[4]} од.")
print(f"S2 -> M3: {res.x[5]} од.")
print(f"Загальні витрати: {res.fun} грн")