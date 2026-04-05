import pandas as pd

df = pd.read_csv("diem_sinhvien.csv")

print("5 dòng đầu:")
print(df.head())

print("\n5 dòng cuối:")
print(df.tail())

print("\nThông tin:")
print(df.info())

print("\nThống kê:")
print(df.describe())

print("\nKích thước:", df.shape)
print("Tên cột:", df.columns.tolist())
