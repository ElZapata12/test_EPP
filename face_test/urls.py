from django.urls import path
from django.views.generic import TemplateView

from face_test import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('index', views.index, name='index'),
    path('hello-vite/', TemplateView.as_view(template_name='face_test/hello_vite.html'))

]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
