from django.urls import path
from .views import black_page, test_images_page, get_youtube_comments

urlpatterns = [
    path('', black_page, name='black_page'),  # ✅ หน้าเว็บหลัก
    path('test-images/', test_images_page, name='test_images'),  # 🔍 หน้าทดสอบรูปภาพ
    path('api/youtube-comments/', get_youtube_comments, name='youtube_comments'),  # 💬 API ดึง YouTube comments
]
