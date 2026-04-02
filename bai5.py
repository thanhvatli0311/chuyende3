import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)
steps = np.random.choice([-1, 1], size=100)
walk = np.cumsum(steps)

plt.figure(figsize=(10, 4))
plt.plot(walk, color='teal', label='Path')
plt.axhline(0, color='red', linestyle='--')
plt.title("Mô phỏng Random Walk 1 chiều")
plt.xlabel("Bước")
plt.ylabel("Vị trí")
plt.grid(True)
plt.show()

# Phần nâng cao: 100 walk
steps_many = np.random.choice([-1, 1], size=(100, 100))
walks_many = np.cumsum(steps_many, axis=1)
hit_10 = np.any(np.abs(walks_many) >= 10, axis=1)
print(f"Số walk chạm ngưỡng |10|: {np.sum(hit_10)}/100")