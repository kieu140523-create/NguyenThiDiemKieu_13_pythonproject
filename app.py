import streamlit as st
import pandas as pd
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
#tạo frame 
import pandas as pd
import matplotlib.pyplot as plt
data = [
    ("Nguyễn Văn An", 9.0, 8.0, 8.5),
    (" Võ Khắc Bình", 8.5, 7.5, 9.0),
    ("Lê thị Kim Chi", 7.5, 8.0, 8.0),
    ("Nguyễn Mạnh Dũng", 9.5, 8.5, 9.0),
    ("Trần Thị Thu Hà", 8.0, 7.0, 8.0),
    ("Hồ thị Mỹ Lan", 7.0, 6.5, 7.5),
    ("Trần Ngọc Minh", 8.5, 9.0, 8.5),
    ("Võ Thành Nam", 7.5, 8.0, 7.0),
    ("Trần Minh Phúc", 8.0, 7.5, 8.5),
    ("Lê Thị Yến Trang", 9.0, 9.5, 9.0)
]
df = pd.DataFrame(data, columns=["Ho_ten", "Chuyen_can", "Giua_ky", "Cuoi_ky"])
df
df["Tong_ket"] = 0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]
def xep_loai_sv(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"
danh_sach_xep_loai = []
for diem in df["Tong_ket"]:
    danh_sach_xep_loai.append(xep_loai_sv(diem))
df["Xep_loai"] = danh_sach_xep_loai
print("BẢNG ĐIỂM SAU KHI TÍNH TỔNG KẾT VÀ XẾP LOẠI:")
print(df)
# tính điểm tổng kết
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

df
#xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
df
#thống kê
diem_trung_binh = df["Tong_ket"].mean()
sinh_vien_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sinh_vien_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sinh_vien_dat = int((df["Tong_ket"] >= 5).sum())

print(f"Điểm tổng kết trung bình: {diem_trung_binh:.2f}")
print("Sinh viên cao nhất:", sinh_vien_cao_nhat["Ho_ten"], "-", sinh_vien_cao_nhat["Tong_ket"])
print("Sinh viên thấp nhất:", sinh_vien_thap_nhat["Ho_ten"], "-", sinh_vien_thap_nhat["Tong_ket"])
print("Số sinh viên đạt:", so_sinh_vien_dat)
#trực quan hóa 
plt.figure(figsize=(10, 5))
plt.barh(df["Ho_ten"], df["Tong_ket"])
plt.title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
plt.xlabel("Điểm tổng kết")
plt.ylabel("Họ và tên")
plt.xlim(0, 10)
plt.grid(axis="x", linestyle="--", alpha=0.4)
plt.tight_layout()
plt.show()
st.caption("Người thực hiện: Nguyễn Thị Diễm Kiều - MSSV: 082308013310")
