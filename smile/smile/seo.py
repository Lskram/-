# ================================================
# 🔍 SEO Configuration - Crystal Music & Media
# ================================================
import os

# ข้อมูลหลักของเว็บไซต์
SITE_NAME = "Crystal Music & Media (CMM)"
SITE_DOMAIN = "cmm-universal.com"
SITE_URL = f"https://{SITE_DOMAIN}"
SITE_LOGO = f"{SITE_URL}/static/images/cmm-logo.png"

# Meta Tags หลัก
DEFAULT_META = {
    'title': 'Crystal Music & Media | ค่ายเพลง MCN และทีมไลฟ์สตรีมมืออาชีพ',
    'description': (
        'CMM - Crystal Music & Media ค่ายเพลงไทยสายแดนซ์ | ศิลปิน GIFTcyou, Thailand Dan Smile, ShiOzzy '
        '| ทีมไลฟ์สดมืออาชีพ Shopee Live, TikTok Live | MCN ไทย | ที่ปรึกษาธุรกิจออนไลน์ | Digital Marketing'
    ),
    'keywords': ', '.join([
        'CMM', 'Crystal Music and Media', 'ค่ายเพลงไทย',
        'GIFTcyou', 'Thailand Dan Smile', 'GIFT', 'ShiOzzy',
        'Thai Pop', 'T-Pop', 'Girl Group Thailand', 'นักร้องไทย', 'ศิลปินไทย',
        'เพลงใหม่ไทย', 'เพลงแดนซ์ไทย', 'Dance Performance', 'Official Music Video',
        'GIFT C Live', 'ทีมไลฟ์สดมืออาชีพ', 'Live ขายของ',
        'Shopee Live', 'TikTok Live', 'ทีมปักตะกร้า',
        'ปั้นแบรนด์ออนไลน์', 'ดูแลร้านค้าออนไลน์',
        'โค้ชการตลาดออนไลน์', 'ที่ปรึกษาธุรกิจออนไลน์',
        'Digital Marketing', 'Ecommerce Thailand',
        'Influencer Marketing', 'MCN ไทย', 'KOL รีวิวสินค้า',
        'ร้านค้าออนไลน์มืออาชีพ', 'สร้างยอดขายออนไลน์',
        'ทำธุรกิจออนไลน์ให้ปัง',
        'YouTube Music', 'Spotify Thailand', 'JOOX', 'Apple Music', 'Tidal',
        'CMM Official', 'Music Video TH', 'Music Production',
        'CMMStudio', 'Gift C You Official', 'Gift Girly Berry',
        'Crystal Bridge'
    ]),
    'author': 'Crystal Music & Media',
    'robots': 'index, follow',
    'language': 'th',
    'revisit_after': '7 days',
}

# Open Graph (Facebook, LINE, Instagram, etc.)
DEFAULT_OG = {
    'type': 'website',
    'site_name': SITE_NAME,
    'locale': 'th_TH',
    'image': SITE_LOGO,
    'image:width': '1200',
    'image:height': '630',
    'image:alt': 'Crystal Music & Media - ค่ายเพลง MCN และทีมไลฟ์สตรีมมืออาชีพ',
}

# Facebook App ID (optional - สำหรับ Facebook Insights)
FACEBOOK_APP_ID = os.getenv('FACEBOOK_APP_ID', '')

# Google Analytics 4
GOOGLE_ANALYTICS_ID = os.getenv('GOOGLE_ANALYTICS_ID', '')

# Google Search Console Verification
GOOGLE_SITE_VERIFICATION = os.getenv('GOOGLE_SITE_VERIFICATION', '')

# Facebook Domain Verification
FACEBOOK_DOMAIN_VERIFICATION = os.getenv('FACEBOOK_DOMAIN_VERIFICATION', '')

# Instagram specific (Instagram จะใช้ Open Graph tags เหมือน Facebook)
# แต่สามารถเพิ่ม profile links ใน Organization schema

# Twitter Card
DEFAULT_TWITTER = {
    'card': 'summary_large_image',
    'site': '@CMMOfficial',  # เปลี่ยนเป็น Twitter handle จริง
    'creator': '@CMMOfficial',
}

# JSON-LD Structured Data
ORGANIZATION_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "Crystal Music & Media",
    "alternateName": "CMM",
    "url": SITE_URL,
    "logo": SITE_LOGO,
    "description": DEFAULT_META['description'],
    "foundingDate": "2020",  # ปรับปีที่ก่อตั้งจริง
    "sameAs": [
        "https://www.youtube.com/@CrystalMusicMedia",  # ใส่ URL จริง
        "https://www.facebook.com/CMMOfficial",
        "https://www.instagram.com/cmmofficial",
        "https://www.tiktok.com/@cmmofficial",
        "https://open.spotify.com/artist/cmmofficial",
    ],
    "contactPoint": {
        "@type": "ContactPoint",
        "contactType": "Customer Service",
        "availableLanguage": ["Thai", "English"]
    }
}

# Artists Schema
ARTISTS = [
    {
        "@context": "https://schema.org",
        "@type": "MusicGroup",
        "name": "GIFTcyou",
        "alternateName": ["GIFT", "Gift C You", "Gift Girly Berry"],
        "genre": ["Thai Pop", "Dance Pop", "T-Pop"],
        "url": f"{SITE_URL}/artists/giftcyou",  # ปรับ URL ตามโครงสร้างจริง
    },
    {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": "Thailand Dan Smile",
        "jobTitle": "Singer, Performer",
        "genre": ["Thai Pop", "Dance"],
        "url": f"{SITE_URL}/artists/thailand-dan-smile",
    },
    {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": "ShiOzzy",
        "jobTitle": "Singer, Performer",
        "genre": ["Thai Pop"],
        "url": f"{SITE_URL}/artists/shiozzy",
    }
]

# Services Schema
SERVICES_SCHEMA = {
    "@context": "https://schema.org",
    "@type": "Service",
    "serviceType": "Digital Marketing & Live Streaming Services",
    "provider": {
        "@type": "Organization",
        "name": "Crystal Music & Media"
    },
    "areaServed": "Thailand",
    "hasOfferCatalog": {
        "@type": "OfferCatalog",
        "name": "CMM Services",
        "itemListElement": [
            {
                "@type": "Offer",
                "itemOffered": {
                    "@type": "Service",
                    "name": "Professional Live Streaming Team",
                    "description": "ทีมไลฟ์สดมืออาชีพ Shopee Live, TikTok Live"
                }
            },
            {
                "@type": "Offer",
                "itemOffered": {
                    "@type": "Service",
                    "name": "MCN & Influencer Marketing",
                    "description": "MCN ไทย, KOL รีวิวสินค้า, Influencer Marketing"
                }
            },
            {
                "@type": "Offer",
                "itemOffered": {
                    "@type": "Service",
                    "name": "E-commerce Consulting",
                    "description": "ปั้นแบรนด์ออนไลน์, ดูแลร้านค้าออนไลน์, สร้างยอดขาย"
                }
            },
            {
                "@type": "Offer",
                "itemOffered": {
                    "@type": "Service",
                    "name": "Music Production",
                    "description": "ค่ายเพลงไทย, Music Video Production, Artist Management"
                }
            }
        ]
    }
}

# Breadcrumb helpers
def generate_breadcrumb_schema(items):
    """
    Generate breadcrumb JSON-LD schema
    items = [
        {'name': 'Home', 'url': '/'},
        {'name': 'Artists', 'url': '/artists'},
        {'name': 'GIFTcyou', 'url': '/artists/giftcyou'},
    ]
    """
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": idx + 1,
                "name": item['name'],
                "item": f"{SITE_URL}{item['url']}"
            }
            for idx, item in enumerate(items)
        ]
    }

# Video Schema helper
def generate_video_schema(video_data):
    """
    Generate VideoObject JSON-LD schema
    video_data = {
        'name': 'Video Title',
        'description': 'Video Description',
        'thumbnail_url': 'https://...',
        'upload_date': '2025-01-01',
        'duration': 'PT3M45S',  # ISO 8601 duration
        'content_url': 'https://www.youtube.com/watch?v=...',
    }
    """
    return {
        "@context": "https://schema.org",
        "@type": "VideoObject",
        "name": video_data.get('name'),
        "description": video_data.get('description'),
        "thumbnailUrl": video_data.get('thumbnail_url'),
        "uploadDate": video_data.get('upload_date'),
        "duration": video_data.get('duration'),
        "contentUrl": video_data.get('content_url'),
        "embedUrl": video_data.get('embed_url'),
    }
