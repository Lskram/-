from django.shortcuts import render
from django.http import JsonResponse
from django.conf import settings
from videos.models import Video_Recommended, Caster
import requests
from datetime import datetime

def black_page(request):
    # ✅ ดึงข้อมูล Videos
    videos = Video_Recommended.objects.all().order_by('-id')

    # ✅ ดึงข้อมูล Casters พร้อม jobs (ใช้ prefetch_related เพื่อลด query)
    # เรียงลำดับจาก created_at ใหม่สุดก่อน (GIFT C YOU ซ้าย, Shi Ozzy ขวา)
    casters = Caster.objects.all().prefetch_related('jobs').order_by('-created_at')

    # ✅ ส่งข้อมูลทั้งคู่ไปที่ template
    context = {
        'videos': videos,
        'casters': casters,
    }

    return render(request, 'black.html', context)


def test_images_page(request):
    # 🔍 หน้าทดสอบแสดงรูปภาพ Caster
    casters = Caster.objects.all().prefetch_related('jobs').order_by('-created_at')

    context = {
        'casters': casters,
    }

    return render(request, 'test_images.html', context)


def get_youtube_comments(request):
    """
    API endpoint สำหรับดึง YouTube comments
    GET /api/youtube-comments/?video_id=cIJQrqAHpZI
    """
    video_id = request.GET.get('video_id', 'cIJQrqAHpZI')  # Default video

    # ตรวจสอบว่ามี API Key หรือไม่
    api_key = settings.YOUTUBE_API_KEY
    if not api_key:
        return JsonResponse({
            'error': 'YouTube API Key not configured',
            'message': 'Please add YOUTUBE_API_KEY in settings.py'
        }, status=500)

    try:
        # เรียก YouTube Data API v3
        url = 'https://www.googleapis.com/youtube/v3/commentThreads'
        params = {
            'key': api_key,
            'videoId': video_id,
            'part': 'snippet',
            'maxResults': 20,  # ดึงมา 20 comments
            'order': 'time',  # เรียงตามเวลาใหม่ล่าสุดก่อน
            'textFormat': 'plainText'
        }

        response = requests.get(url, params=params, timeout=10)

        if response.status_code != 200:
            return JsonResponse({
                'error': 'YouTube API Error',
                'status_code': response.status_code,
                'message': response.json().get('error', {}).get('message', 'Unknown error')
            }, status=response.status_code)

        data = response.json()

        # แปลงข้อมูลให้เป็น format ที่ง่ายต่อการใช้งาน
        comments = []
        for item in data.get('items', []):
            snippet = item['snippet']['topLevelComment']['snippet']

            # คำนวณเวลาที่ผ่านมา
            published_at = datetime.fromisoformat(snippet['publishedAt'].replace('Z', '+00:00'))
            time_diff = datetime.now(published_at.tzinfo) - published_at

            if time_diff.days > 0:
                time_ago = f"{time_diff.days} วันที่ผ่านมา"
            elif time_diff.seconds // 3600 > 0:
                time_ago = f"{time_diff.seconds // 3600} ชั่วโมงที่ผ่านมา"
            elif time_diff.seconds // 60 > 0:
                time_ago = f"{time_diff.seconds // 60} นาทีที่ผ่านมา"
            else:
                time_ago = "เมื่อสักครู่"

            comments.append({
                'id': item['id'],
                'author': snippet['authorDisplayName'],
                'author_profile_image': snippet['authorProfileImageUrl'],  # รูป profile จริง
                'author_channel_url': snippet['authorChannelUrl'],
                'text': snippet['textDisplay'],
                'likes': snippet['likeCount'],
                'time_ago': time_ago,
                'published_at': snippet['publishedAt']
            })

        return JsonResponse({
            'success': True,
            'video_id': video_id,
            'total_comments': data.get('pageInfo', {}).get('totalResults', 0),
            'comments': comments
        })

    except requests.Timeout:
        return JsonResponse({
            'error': 'Request Timeout',
            'message': 'YouTube API request took too long'
        }, status=504)
    except Exception as e:
        return JsonResponse({
            'error': 'Internal Server Error',
            'message': str(e)
        }, status=500)