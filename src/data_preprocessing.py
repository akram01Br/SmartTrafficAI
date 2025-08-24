"""
data_preprocessing.py
وحدة معالجة البيانات لمشروع SmartTrafficAI
"""

import pandas as pd
import os

def load_and_preprocess(data_dir='/content/drive/MyDrive/SmartTrafficAI/data'):
    # تحميل البيانات
    traffic = pd.read_csv(os.path.join(data_dir, 'traffic_history.csv'))
    weather = pd.read_csv(os.path.join(data_dir, 'weather_data.csv'))
    events = pd.read_csv(os.path.join(data_dir, 'events_data.csv'))

    # دمج البيانات على العمود المشترك 'datetime'
    df = traffic.merge(weather, on='datetime', how='left')
    df = df.merge(events, on='datetime', how='left')

    # معالجة القيم المفقودة
    df.fillna(0, inplace=True)

    # تحويل العمود datetime إلى نوع تاريخي
    df['datetime'] = pd.to_datetime(df['datetime'], errors='coerce')

    return df


if __name__ == "__main__":
    data = load_and_preprocess()
    print(data.head())
