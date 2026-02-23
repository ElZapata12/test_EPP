import os

import cv2
import django
import face_recognition
import numpy as np
from faker import Faker

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Performance_tests.settings')
django.setup()


from users.models import User



def search_worker(image):
    face_locations = face_recognition.face_locations(image)
    encoding = face_recognition.face_encodings(image, face_locations)

    for name, tensor_faces in User.objects.values_list('id', 'tensor_faces'):
        tensors = np.array(tensor_faces, dtype=np.float32)
        for tensor in tensors:
            value = face_recognition.compare_faces(tensor, encoding, 0.4)
            if value == np.True_:
                return name
    return False



