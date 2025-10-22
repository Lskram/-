from django.shortcuts import render
from django.http import JsonResponse
from django.conf import settings
from django.views.decorators.cache import cache_page
from videos.models import Video_Recommended, Caster
from pages.models import YouTubeVideo
import requests
from datetime import datetime


# ✅ Helper function เพื่อลด duplicate code
def get_casters_optimized():
    """ดึงข้อมูล Casters พร้อม jobs โดยใช้ prefetch_related เพื่อป้องกัน N+1 query"""
    return Caster.objects.prefetch_related('jobs').all().order_by('-created_at')


def black_page(request):
    # ✅ ดึงข้อมูล Videos พร้อม prefetch types เพื่อป้องกัน N+1 query
    videos = Video_Recommended.objects.prefetch_related('types').all().order_by('-id')

    # ✅ ดึงข้อมูล Casters พร้อม jobs (ใช้ helper function)
    casters = get_casters_optimized()

    # ✅ ส่งข้อมูลทั้งคู่ไปที่ template
    context = {
        'videos': videos,
        'casters': casters,
    }

    return render(request, 'black.html', context)


def test_images_page(request):
    # 🔍 หน้าทดสอบแสดงรูปภาพ Caster (ใช้ helper function)
    casters = get_casters_optimized()

    context = {
        'casters': casters,
    }

    return render(request, 'test_images.html', context)


@cache_page(60 * 3)  # Cache เป็นเวลา 3 นาที (180 วินาที) เพื่อให้ sync ไวขึ้น
def get_youtube_comments(request):
    """
    API endpoint สำหรับดึง YouTube comments พร้อม caching
    GET /api/youtube-comments/?video_id=cIJQrqAHpZI

    ✅ Cache: 3 นาที เพื่อให้ comments ใหม่แสดงเร็ว พร้อมประหยัด API quota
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
            'maxResults': 30,  # ดึงมา 30 comments (เพิ่มจาก 20)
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