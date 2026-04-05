import pandas as pd

data = {
    "MaSP": ["SP01", "SP02", "SP03", "SP04", "SP05", "SP06", "SP07", "SP08"],
    "TenSP": ["Chuot", "Ban phim", "Man hinh", "USB", "Laptop", "Loa", "Tai nghe", "Webcam"],
    "LoaiHang": ["Phu kien", "Phu kien", "Thiet bi", "Phu kien", "Thiet bi", "Thiet bi", "Phu kien", "Thiet bi"],
    "DonGia": [150000, 300000, 2500000, 180000, 14500000, 750000, 450000, 900000],
    "SoLuongTon": [25, 18, 7, 40, 5, 12, 20, 8]
}

df = pd.DataFrame(data)

# Tính giá trị tồn kho
df["GiaTriTonKho"] = df["DonGia"] * df["SoLuongTon"]

# Sản phẩm giá > 500k
print("Sản phẩm > 500k:")
print(df[df["DonGia"] > 500000])

# Sắp xếp giảm dần
print("\nSắp xếp theo giá trị tồn kho:")
print(df.sort_values(by="GiaTriTonKho", ascending=False))

# Sản phẩm tồn < 10
print("\nSản phẩm sắp hết hàng:")
print(df[df["SoLuongTon"] < 10])
