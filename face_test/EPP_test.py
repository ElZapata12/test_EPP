import os
import time
import django
from ultralytics import YOLO
import cv2

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Performance_tests.settings')
django.setup()



model = YOLO("../media/best.pt")



def check_EPP(image):
    classes = [1, 2, 3, 6, 7]
    results = model(image, classes=classes, conf=0.5, verbose=False, stream=True)


    return results



