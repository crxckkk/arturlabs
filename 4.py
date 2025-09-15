import numpy as np
import matplotlib.pyplot as plt
N = 6
file_path = '4.txt'
A = np.loadtxt(file_path, dtype=int)
print("Матрица A:")
print(A)
K = int(input("Введите K: "))
F = A.copy()
half_N = N // 2
B, C, D, E = A[:half_N, :half_N], A[:half_N, half_N:], A[half_N:, :half_N], A[half_N:, half_N:]
if np.sum(B == 0) > np.sum(E == 0):
    print("Замена B и C симметрично")
    F[:half_N, half_N:], F[:half_N, :half_N] = B[:, ::-1], C[:, ::-1]
else:
    print("Замена B и E несимметрично")
    F[:half_N, :half_N], F[half_N:, half_N:] = E, B
det_A, trace_F = np.linalg.det(A), np.trace(F)
if det_A > trace_F:
    result = A * A.T - K * F
else:
    A_inv, F_inv, G = np.linalg.inv(A), np.linalg.inv(F), np.tril(A)
    result = (A_inv + G - F_inv) * K
print("\nМатрица F:")
print(F)
print("\nРезультат вычислений:")
print(result)
plt.figure(figsize=(10, 8))
# График 2: Тепловая карта F
plt.subplot(2, 2, 1)
plt.title("Матрица F")
plt.imshow(F, cmap='plasma')
plt.colorbar()
# График 3: Гистограмма значений результата
plt.subplot(2, 2, 2)
plt.title("Гистограмма значений матрицы F")
plt.hist(F.flatten(), bins=30, color='blue', alpha=1)
plt.xlabel("Значения")
plt.ylabel("Частота")
# График 4: Линейный график средних значений строк результата
plt.subplot(2, 2, 3)
plt.title("Средние значения строк матрицы F")
plt.plot(np.mean(F, axis=1), marker='o', color='red')
plt.xlabel("Номер строки")
plt.ylabel("Среднее значение")
plt.tight_layout()
plt.show()
