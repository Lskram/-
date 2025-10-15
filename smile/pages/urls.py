from django.urls import path
from .views import black_page, test_images_page

urlpatterns = [
    path('', black_page, name='black_page'),  # ✅ หน้าเว็บหลัก
    path('test-images/', test_images_page, name='test_images'),  # 🔍 หน้าทดสอบรูปภาพ
]
