import pandas as pd

# Giả lập dữ liệu thô
data = {
    "MaSV": ["SV01", "SV02", "SV03", "SV03", "SV05", "SV06", "SV07", "SV08"],
    "Tuoi": [20, 21, 19, 19, None, 22, 35, 20],
    "GioiTinh": ["Nam", "Nữ", "nu", "nu", "Nam", "Nữ", "Nam", None],
    "GioTuHoc": [2.5, 3, None, 4, 2, 10, -1, 3.5],
    "GioMangXaHoi": [4, 5, 3.5, 3.5, 20, 2, 5, None],
    "DiemTB": [3.1, 2.8, 3.5, 3.5, 2.0, 3.8, 4.5, None]
}
df = pd.DataFrame(data)

# 1. Làm sạch
df = df.drop_duplicates(subset="MaSV")
df["GioiTinh"] = df["GioiTinh"].str.capitalize().replace({"Nu": "Nữ"}).fillna("Không rõ")

cols_numeric = ["Tuoi", "GioTuHoc", "GioMangXaHoi", "DiemTB"]
for col in cols_numeric:
    df[col] = df[col].fillna(df[col].mean())

# 2. Xử lý ngoại lệ (Outliers)
df.loc[df["Tuoi"] > 30, "Tuoi"] = df["Tuoi"].mean()
df.loc[df["GioTuHoc"] < 0, "GioTuHoc"] = df["GioTuHoc"].mean()
df.loc[df["DiemTB"] > 4.0, "DiemTB"] = df["DiemTB"].mean()

print("Dữ liệu sau khi làm sạch:\n", df)