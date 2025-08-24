import sys
sys.path.append('/content/drive/MyDrive/SmartTrafficAI/src')

from data_preprocessing import load_and_preprocess
from traffic_prediction import train_traffic_model
from vehicle_detection import detect_vehicles
from route_recommendation import recommend_route

if __name__ == '__main__':
    df = load_and_preprocess()
    print(df.head())
