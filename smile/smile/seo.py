# ================================================
# 🔍 SEO Configuration - Crystal Music & Media
# ================================================
from decouple import config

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
        # Brand & Company
        'CMM', 'Crystal Music and Media', 'CrystalMusicAndMedia', 'CMM Official', 'CMMStudio', 'Crystal Bridge',
        'คริสตัล มิวสิก แอนด์ มีเดีย', 'ค่ายเพลงไทย', 'Music Thailand', 'สตูดิโอ', 'Music Studio',

        # Songs & Singles
        'เสียงของหัวใจ', 'Lubb-d-upp', 'ซิงเกิลใหม่', 'เพลงไทย',

        # Artists
        'GIFTcyou', 'GIFT', 'Gift C You', 'Gift C You Official', 'Gift Girly Berry', 'GiftGirlyBerry',
        'Thailand Dan Smile', 'ThailandDanSmile', 'ShiOzzy',
        'นักร้องไทย', 'ศิลปินไทย',

        # Music Genre & Style
        'Thai Pop', 'T-Pop', 'TPop', 'เพลงป๊อป', 'เพลงรัก', 'Love song',
        'Dance Performance', 'DancePerformance',
        'Girl Group Thailand', 'GirlGroupThailand',
        'เพลงใหม่ไทย', 'เพลงแดนซ์ไทย', 'Official Music Video', 'OfficialMusicVideo', 'Official MV',
        'Music Video TH', 'MusicVideoTH', 'มิวสิกวิดีโอ', 'วิดีโอเพลง',
        'Lyrics', 'เนื้อเพลง',
        'Music Production', 'MusicProduction',

        # Live Streaming Services
        'GIFT C Live', 'GIFTCLive', 'ทีมไลฟ์สดมืออาชีพ', 'Live ขายของ', 'Liveขายของ',
        'Shopee Live', 'ShopeeLive', 'TikTok Live', 'TikTokLive',
        'ทีมปักตะกร้า',

        # Business Services
        'ปั้นแบรนด์ออนไลน์', 'ดูแลร้านค้าออนไลน์',
        'โค้ชการตลาดออนไลน์', 'ที่ปรึกษาธุรกิจออนไลน์',
        'ร้านค้าออนไลน์มืออาชีพ', 'สร้างยอดขายออนไลน์',
        'ทำธุรกิจออนไลน์ให้ปัง',

        # Marketing & MCN
        'Digital Marketing', 'DigitalMarketing',
        'Ecommerce Thailand', 'EcommerceThailand',
        'Influencer Marketing', 'InfluencerMarketing',
        'MCN ไทย', 'MCNไทย', 'KOL รีวิวสินค้า', 'KOLรีวิวสินค้า',

        # Music Platforms
        'YouTube Music', 'YouTubeMusic', 'Spotify Thailand', 'SpotifyThailand',
        'JOOX', 'Apple Music', 'AppleMusic', 'Tidal'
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
FACEBOOK_APP_ID = config('FACEBOOK_APP_ID', default='')

# Google Analytics 4
GOOGLE_ANALYTICS_ID = config('GOOGLE_ANALYTICS_ID', default='')

# Google Search Console Verification
GOOGLE_SITE_VERIFICATION = config('GOOGLE_SITE_VERIFICATION', default='')

# Facebook Domain Verification
FACEBOOK_DOMAIN_VERIFICATION = config('FACEBOOK_DOMAIN_VERIFICATION', default='')

# Instagram specific (Instagram จะใช้ Open Graph tags เหมือน Facebook)
# แต่สามารถเพิ่ม profile links ใน Organization schema

# Social Media Hashtags
SOCIAL_MEDIA_HASHTAGS = [
    # Brand & Company
    '#CMM', '#CrystalMusicAndMedia', '#CMMOfficial', '#CMMStudio', '#CrystalBridge',
    '#คริสตัลมิวสิกแอนด์มีเดีย', '#ค่ายเพลง', '#สตูดิโอ',

    # Songs & Singles
    '#เสียงของหัวใจ', '#Lubbdupp', '#ซิงเกิลใหม่', '#เพลงไทย',

    # Artists
    '#GIFTcyou', '#GIFT', '#GiftCYouOfficial', '#GiftGirlyBerry',
    '#ThailandDanSmile', '#ShiOzzy',
    '#นักร้องไทย', '#ศิลปินไทย',

    # Music
    '#ThaiPop', '#TPop', '#เพลงป๊อป', '#เพลงรัก', '#Lovesong',
    '#GirlGroupThailand', '#MusicThailand',
    '#เพลงใหม่ไทย', '#เพลงแดนซ์ไทย', '#DancePerformance',
    '#OfficialMusicVideo', '#OfficialMV', '#มิวสิกวิดีโอ', '#วิดีโอเพลง',
    '#Lyrics', '#เนื้อเพลง',
    '#MusicVideoTH', '#MusicProduction',

    # Live Streaming
    '#GIFTCLive', '#ทีมไลฟ์สดมืออาชีพ', '#Liveขายของ',
    '#ShopeeLive', '#TikTokLive', '#ทีมปักตะกร้า',

    # Business Services
    '#ปั้นแบรนด์ออนไลน์', '#ดูแลร้านค้าออนไลน์',
    '#โค้ชการตลาดออนไลน์', '#ที่ปรึกษาธุรกิจออนไลน์',
    '#ร้านค้าออนไลน์มืออาชีพ', '#สร้างยอดขายออนไลน์', '#ทำธุรกิจออนไลน์ให้ปัง',

    # Marketing
    '#DigitalMarketing', '#EcommerceThailand', '#InfluencerMarketing',
    '#MCNไทย', '#KOLรีวิวสินค้า',

    # Platforms
    '#YouTubeMusic', '#SpotifyThailand', '#JOOX', '#AppleMusic', '#Tidal',
]

# Formatted hashtags for easy copy-paste
HASHTAGS_STRING = ' '.join(SOCIAL_MEDIA_HASHTAGS)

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
