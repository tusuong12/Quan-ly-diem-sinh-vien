import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
# Cấu hình trang Web App
st.set_page_config(page_title = "Quản lý điểm sinh viên", layout = "centered")
#1. Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
#2. Bảng điểm của 10 sinh viên
DataFrame = ["Họ và tên", "Điểm chuyên cần", "Điểm giữa kỳ", "Điểm cuối kỳ"]
nguoi1 = ["Trương Hoàng Khang", 10, 9, 8]
nguoi2 = ["Lê Nguyễn Hồng Thơ", 9, 7, 9]
nguoi3 = ["Lê Trương Minh Hạ", 7, 8, 2]
nguoi4 = ["Nguyễn Quang Vinh", 9, 10, 8]
nguoi5 = ["Nguyễn Ngọc Ngân", 8, 2, 9]
nguoi6 = ["Nguyễn Lan Hương", 9, 7, 9]
nguoi7 = ["Huỳnh Ngọc Thơ", 8, 7, 9]
nguoi8 = ["Trần Chí Toàn", 7, 9, 8]
nguoi9 = ["Nguyễn Văn Trọng", 8, 9, 3]
nguoi10 = ["Phạm Nguyễn Ngọc Dung", 9, 8, 9]
ds = [nguoi1, nguoi2, nguoi3, nguoi4, nguoi5, nguoi6, nguoi7, nguoi8, nguoi9, nguoi10]
df = pd.DataFrame(ds, columns = DataFrame)
df.index = range(1, 11)
# Tính điểm tổng kết
df["Điểm tổng kết"] = ( df["Điểm chuyên cần"]*0.2 + df["Điểm giữa kỳ"]*0.3 + df["Điểm cuối kỳ"]*0.5)
# Xếp loại sinh viên
def Xếp_loại (diemtongket):
  if diemtongket >= 8.5:
    return ("Giỏi")
  elif 7 < diemtongket < 8.5:
    return ("Khá")
  elif 5 < diemtongket < 7:
    return ("Trung bình")
  else:
    return ("Yếu")
df["Xếp_loại"] = df["Điểm tổng kết"].apply(Xếp_loại)
# Hiển thị bảng điểm của 10 sinh viên
st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width = True)
#3. Thống kê lớp học
st.subheader("Thống kê kết quả học tập")
diemtongkettb = df["Điểm tổng kết"].mean()
caonhat = df.loc[df["Điểm tổng kết"].idxmax()]
thapnhat = df.loc[df["Điểm tổng kết"].idxmin()]
sinhviendat = (df["Điểm tổng kết"] >= 5).sum()
st.write("Điểm tổng kết trung bình của lớp:", round(diemtongkettb, 1))
st.write("Sinh viên có điểm tổng kết cao nhất:", caonhat["Họ và tên"], caonhat["Điểm tổng kết"])
st.write("Sinh viên có điểm tổng kết thấp nhất:", thapnhat["Họ và tên"], thapnhat["Điểm tổng kết"])
st.write("Số sinh viên đạt(điểm tổng kết>=5):", sinhviendat)
#4. Danh sách xổ xuống (Selectbox) tra cứu điểm sinh viên
st.subheader("Tra cứu điểm sinh viên")
tensinhvien = st.selectbox("Chọn sinh viên cần xem:", df["Họ và tên"])
sinhvienchon = df[df["Họ và tên"] == tensinhvien].iloc[0]
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Chuyên cần", sinhvienchon["Điểm chuyên cần"])
col2.metric("Giữa kỳ", sinhvienchon["Điểm giữa kỳ"])
col3.metric("Cuối kỳ", sinhvienchon["Điểm cuối kỳ"])
col4.metric("Điểm tổng kết", sinhvienchon["Điểm tổng kết"])
col5.metric("Xếp loại", sinhvienchon["Xếp_loại"])
#5. Biểu dồ cột điểm tổng kết của 10 sinh viên
st.subheader("Biểu đồ cột điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize = (8, 4.5))
df_plot = df.iloc[ : : -1]
ax.barh(df_plot["Họ và tên"], df_plot["Điểm tổng kết"], color = "#1f77b4", height = 0.6)
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")
ax.set_xlim(0, 10)
ax.grid(axis = "x", linestyle = "--", alpha = 0.5)
st.pyplot(fig)
#6. Thông tin người tạo ứng dụng
st.divider()
st.caption("Người thực hiện: Võ Thị Tú Sương - MSSV: 082308011598")
