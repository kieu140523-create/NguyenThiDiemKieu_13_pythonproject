import streamlit as st
import pandas as pd
st.title("Chương trình tính điểm tổng kết và xếp loại sinh viên")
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
st.caption("Người thực hiện: Nguyễn Thị Diễm Kiều - MSSV: 082308013310")
