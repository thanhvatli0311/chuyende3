import numpy as np

A = np.array([[2, 1], [1, 3]])
B = np.array([[4, 2], [1, 5]])

print("A + B =\n", A + B)
print("Tích ma trận A @ B =\n", A @ B)

det_A = np.linalg.det(A)
if det_A != 0:
    inv_A = np.linalg.inv(A)
    print("Ma trận nghịch đảo A^-1 =\n", inv_A)
else:
    print("Ma trận A không có nghịch đảo (det = 0)")

# Giải hệ phương trình
b = np.array([5, 7])
solution = np.linalg.solve(A, b)
print("Nghiệm x, y của hệ phương trình:", solution)

# Kiểm tra lại: A * solution phải bằng b
check = np.allclose(A @ solution, b)
print("Kiểm tra lại nghiệm:", "Đúng" if check else "Sai")