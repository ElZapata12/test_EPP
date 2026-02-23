
from face_test.EPP_test import *
from face_test.face_recognition_test import search_worker

image = cv2.imread('../media/img_1.png')
from users.models import User

print("Reconocimiento facial || Numero total de trabajadores: 25 || Rostros por trabajador: 50 || Resolución imagen: 400x400 ")
begin = time.time()

search_worker(image)

end = time.time()

print(end-begin)


