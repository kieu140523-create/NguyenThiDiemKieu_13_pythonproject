
# QUAN LY DIEM SINH VIEN - STREAMLIT

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. CAU HINH TRANG WEB
st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="📚",
    layout="wide"
)

# 2. TAO DU LIEU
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

df = pd.DataFrame(data)

# 3. TINH DIEM TONG KET
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# 4. XEP LOAI SINH VIEN
def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7:
        return "Kha"
    elif diem >= 5:
        return "Trung binh"
    else:
        return "Yeu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 5. TIEU DE
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê điểm sinh viên")

st.divider()

# 6. HIEN THI BANG DIEM
st.subheader("1. Bảng điểm sinh viên")

bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang_diem, use_container_width=True)

# 7. THONG KE
st.subheader("2. Thống kê kết quả học tập")

diem_tb = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", round(diem_tb, 2))
col2.metric("Điểm cao nhất", sv_cao_nhat["Tong_ket"])
col3.metric("Điểm thấp nhất", sv_thap_nhat["Tong_ket"])
col4.metric("Số sinh viên đạt", so_sv_dat)

st.write(
    "Sinh viên có điểm cao nhất:",
    sv_cao_nhat["Ho_ten"]
)

st.write(
    "Sinh viên có điểm thấp nhất:",
    sv_thap_nhat["Ho_ten"]
)

st.divider()

# 8. CHON SINH VIEN
st.subheader("3. Tra cứu thông tin sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("### Thông tin sinh viên:", ten_sv)

col1, col2, col3 = st.columns(3)

col1.metric("Điểm chuyên cần", sv["Chuyen_can"])
col2.metric("Điểm giữa kỳ", sv["Giua_ky"])
col3.metric("Điểm cuối kỳ", sv["Cuoi_ky"])

col4, col5 = st.columns(2)

col4.metric("Điểm tổng kết", sv["Tong_ket"])
col5.metric("Xếp loại", sv["Xep_loai"])

st.divider()

# 9. VE BIEU DO
st.subheader("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df["Ho_ten"], df["Tong_ket"])

ax.set_title("DIEM TONG KET CUA 10 SINH VIEN")
ax.set_xlabel("Diem tong ket")
ax.set_ylabel("Ho ten sinh vien")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)

st.pyplot(fig)

# 10. THONG TIN NGUOI TAO
st.divider()

st.caption("Người thực hiện: Nguyễn Thị Diễm Kiều")
st.caption("MSSV:082308013310")

