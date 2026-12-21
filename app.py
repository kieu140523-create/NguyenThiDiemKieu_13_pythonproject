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
