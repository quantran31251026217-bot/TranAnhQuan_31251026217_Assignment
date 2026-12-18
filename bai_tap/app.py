import streamlit as st
import pandas as pd

st.title("Dashboard siêu thị - Trần Anh Quân")
df = pd.read_csv("../data/supermarket_sales.csv", parse_dates=["ngay"])
thanh_pho = st.selectbox("Chọn thành phố", ["Tất cả"] + sorted(df["thanh_pho"].unique().tolist()))
nhom = st.selectbox("Chọn nhóm hàng", ["Tất cả"] + sorted(df["nhom_hang"].unique().tolist()))
if thanh_pho != "Tất cả":
    df = df[df["thanh_pho"] == thanh_pho]
if nhom != "Tất cả":
    df = df[df["nhom_hang"] == nhom]
st.metric("Số hóa đơn", len(df))
st.metric("Doanh thu (triệu đ)", round(df["tong_tien"].sum() / 1000, 2))
df["thang"] = df["ngay"].dt.month
st.bar_chart(df.groupby("thang")["tong_tien"].sum() / 1000)
