# app.py 예시
import streamlit as st
import pandas as pd
import numpy as np

st.title("나의 첫 스트림릿 시각화 대시보드")
st.write("간단한 꺾은선 그래프 예시입니다.")

# 임의의 데이터 생성
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['a', 'b', 'c']
)

# 스트림릿 내장 차트로 시각화
st.line_chart(chart_data)