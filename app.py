import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Tiêu đề ứng dụng
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Tạo dữ liệu (Giống trên Google Colab của bạn)
data = {
    'Họ tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyên cần': [8.0, 9.0, 7.0, 9.5, 8.0, 6.0, 9.0, 7.5, 8.0, 9.5],
    'Giữa kỳ': [7.5, 8.0, 6.0, 9.0, 7.0, 5.5, 8.5, 6.5, 7.0, 9.0],
    'Cuối kỳ': [8.0, 8.5, 6.5, 9.0, 7.0, 6.0, 8.5, 7.0, 7.5, 9.5]
}
df = pd.DataFrame(data)

# Tính điểm tổng kết
df['Tổng kết'] = (0.2 * df['Chuyên cần'] + 0.3 * df['Giữa kỳ'] + 0.5 * df['Cuối kỳ']).round(2)

# Hàm xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

# 3. Hiển thị bảng điểm
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

# 4. Hiển thị thông tin thống kê
st.subheader("Thống kê lớp học")
diem_tb = df['Tổng kết'].mean()
sv_cao_nhat = df.loc[df['Tổng kết'].idxmax()]
sv_thap_nhat = df.loc[df['Tổng kết'].idxmin()]
so_sv_dat = (df['Tổng kết'] >= 5).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
    st.metric("Số sinh viên đạt (>= 5)", f"{so_sv_dat} sinh viên")
with col2:
    st.info(f"**Cao nhất:** {sv_cao_nhat['Họ tên']} ({sv_cao_nhat['Tổng kết']} điểm)")
    st.warning(f"**Thấp nhất:** {sv_thap_nhat['Họ tên']} ({sv_thap_nhat['Tổng kết']} điểm)")

# 5. Danh sách xổ xuống (Selectbox) chọn sinh viên
st.subheader("Tra cứu điểm từng sinh viên")
ten_chon = st.selectbox("Chọn một sinh viên để xem chi tiết:", df['Họ tên'])
sv = df[df['Họ tên'] == ten_chon].iloc[0]

st.write(f"- **Chuyên cần:** {sv['Chuyên cần']}")
st.write(f"- **Giữa kỳ:** {sv['Giữa kỳ']}")
st.write(f"- **Cuối kỳ:** {sv['Cuối kỳ']}")
st.write(f"- **Điểm tổng kết:** {sv['Tổng kết']}")
st.write(f"- **Xếp loại:** {sv['Xếp loại']}")

# 6. Hiển thị biểu đồ cột điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df['Họ tên'], df['Tổng kết'], color='cornflowerblue')
ax.set_title('Biểu đồ điểm tổng kết của 10 sinh viên', fontsize=14, fontweight='bold')
ax.set_xlabel('Điểm tổng kết')
ax.set_ylabel('Họ tên sinh viên')
ax.set_xlim(0, 10)
st.pyplot(fig)

# 7. Thông tin người tạo (chữ nhỏ ở cuối trang)
st.markdown("---")
st.caption("Người tạo ứng dụng: Trần Thị Huỳnh Thanh - MSSV: 082308002570")
