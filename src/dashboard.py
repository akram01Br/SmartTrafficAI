"""
لوحة التحكم باستخدام Streamlit
"""

import streamlit as st
import pandas as pd
import plotly.express as px

def launch_dashboard(df):
    st.title("لوحة تحكم حركة المرور الذكية")
    st.write("عرض حي للتنبؤات وحالة الطرق")

    st.subheader("خريطة الازدحام")
    fig = px.density_mapbox(df, lat='lat', lon='lon', z='traffic_volume',
                            radius=10, center=dict(lat=36.8, lon=10.1),
                            zoom=10, mapbox_style="stamen-terrain")
    st.plotly_chart(fig)
