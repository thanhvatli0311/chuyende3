import numpy as np

scores = np.array([
    [7.5, 8.0, 6.5, 9.0],
    [6.0, 7.0, 7.5, 8.0],
    [8.5, 9.0, 8.0, 9.5],
    [5.5, 6.0, 6.5, 7.0],
    [9.0, 8.5, 9.5, 8.0]
])
# Z-score normalization
mean_col = np.mean(scores, axis=0)
std_col = np.std(scores, axis=0)
z_scores = (scores - mean_col) / std_col

print("Ma trận sau chuẩn hóa Z-score:\n", np.round(z_scores, 2))
print("Kiểm tra trung bình các cột (nên xấp xỉ 0):", np.round(np.mean(z_scores, axis=0), 2))

# Mở rộng: Chuẩn hóa Min-Max [0, 1]
min_col = np.min(scores, axis=0)
max_col = np.max(scores, axis=0)
min_max_scores = (scores - min_col) / (max_col - min_col)
print("\nMa trận sau chuẩn hóa Min-Max [0, 1]:\n", np.round(min_max_scores, 2))