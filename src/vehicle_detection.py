"""
كشف المركبات باستخدام YOLOv8
"""

from ultralytics import YOLO

def detect_vehicles(video_path, model_path='yolov8n.pt'):
    model = YOLO(model_path)
    results = model.predict(video_path, save=True)
    return results
