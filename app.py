import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Excel 数据看板", layout="wide")
st.title("📊 Excel 数据可视化看板")

uploaded_file = st.file_uploader("上传 Excel 文件（.xlsx 或 .xls）", type=["xlsx", "xls"])

if uploaded_file is not None:
    # 读取所有工作表名称
    xls = pd.ExcelFile(uploaded_file)
    sheet_names = xls.sheet_names
    
    # 侧边栏选择工作表
    selected_sheet = st.sidebar.selectbox("选择工作表", sheet_names)
    
    # 读取所选工作表
    df = pd.read_excel(uploaded_file, sheet_name=selected_sheet)
    
    st.subheader(f"📋 工作表：{selected_sheet}")
    st.dataframe(df, use_container_width=True)
    
    # 自动识别数字列用于绘图
    numeric_cols = df.select_dtypes(include='number').columns.tolist()
    
    if len(numeric_cols) >= 1:
        st.subheader("📈 自动生成图表")
        
        col1, col2 = st.columns(2)
        with col1:
            x_axis = st.selectbox("X 轴（分类）", df.columns, key="x")
        with col2:
            y_axis = st.selectbox("Y 轴（数值）", numeric_cols, key="y")
        
        chart_type = st.radio("图表类型", ["柱状图", "折线图", "散点图"], horizontal=True)
        
        if chart_type == "柱状图":
            fig = px.bar(df, x=x_axis, y=y_axis, title=f"{y_axis} 按 {x_axis}")
        elif chart_type == "折线图":
            fig = px.line(df, x=x_axis, y=y_axis, title=f"{y_axis} 趋势", markers=True)
        else:
            fig = px.scatter(df, x=x_axis, y=y_axis, title=f"{x_axis} vs {y_axis}")
        
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("当前工作表中没有可绘图的数字列，仅展示表格。")
else:
    st.info("👆 请上传一个 Excel 文件开始分析")