# 🔍 SEO Configuration Guide - Crystal Music & Media

## ✅ สิ่งที่ได้ติดตั้งแล้ว

### 1. **Meta Tags**
- ✅ Title tags
- ✅ Description meta tags
- ✅ Keywords meta tags
- ✅ Author & robots meta
- ✅ Canonical URLs
- ✅ Language tags

### 2. **Open Graph Tags** (Facebook, LINE, Social Media)
- ✅ og:type, og:url, og:title
- ✅ og:description, og:image
- ✅ og:site_name, og:locale
- ✅ Image dimensions (1200x630)

### 3. **Twitter Card Tags**
- ✅ summary_large_image card
- ✅ Twitter site & creator
- ✅ Title, description, image

### 4. **JSON-LD Structured Data**
- ✅ Organization schema
- ✅ Services schema
- ✅ Artist schemas (GIFTcyou, Thailand Dan Smile, ShiOzzy)
- ✅ Breadcrumb & Video helpers

### 5. **Technical SEO**
- ✅ robots.txt at `/robots.txt`
- ✅ sitemap.xml at `/sitemap.xml`
- ✅ Context processor for dynamic SEO data

---

## 🎯 Keywords ที่ติดตั้งแล้ว

```
#CMM #CrystalMusicAndMedia #GIFTcyou #ThailandDanSmile
#GIFT #ShiOzzy #DancePerformance #OfficialMusicVideo
#ThaiPop #TPop #GirlGroupThailand #MusicThailand
#CMMStudio #GiftCYouOfficial #GiftGirlyBerry
#นักร้องไทย #ศิลปินไทย #เพลงใหม่ไทย #เพลงแดนซ์ไทย

#GIFTCLive #ทีมไลฟ์สดมืออาชีพ #Liveขายของ
#ShopeeLive #TikTokLive #ทีมปักตะกร้า
#ปั้นแบรนด์ออนไลน์ #ดูแลร้านค้าออนไลน์
#โค้ชการตลาดออนไลน์ #ที่ปรึกษาธุรกิจออนไลน์

#DigitalMarketing #EcommerceThailand #InfluencerMarketing
#MCNไทย #KOLรีวิวสินค้า #ร้านค้าออนไลน์มืออาชีพ
#สร้างยอดขายออนไลน์ #ทำธุรกิจออนไลน์ให้ปัง

#YouTubeMusic #SpotifyThailand #JOOX #AppleMusic #Tidal
#CMMOfficial #MusicVideoTH #MusicProduction #CrystalBridge
```

---

## 🚀 ขั้นตอนการตั้งค่าก่อน Deploy

### **1. แก้ไข SITE_DOMAIN** (smile/smile/seo.py:7)
```python
SITE_DOMAIN = "yourdomain.com"  # เปลี่ยนเป็น domain จริง เช่น "crystalmusicmedia.com"
```

### **2. สร้างรูปภาพ Open Graph** (1200x630 px)
สร้างรูปภาพสำหรับแชร์ Social Media:
- ขนาด: **1200 x 630 pixels**
- ชื่อไฟล์: `cmm-og-image.png`
- บันทึกที่: `smile/static/images/cmm-og-image.png`

**คำแนะนำ:**
- ใส่โลโก้ CMM
- ใส่ข้อความสั้นๆ เช่น "Crystal Music & Media"
- ใช้สีสันสดใสที่เข้ากับแบรนด์

### **3. อัพเดท Social Media URLs** (smile/smile/seo.py:70-76)
```python
"sameAs": [
    "https://www.youtube.com/@CrystalMusicMedia",  # ใส่ URL จริง
    "https://www.facebook.com/CMMOfficial",
    "https://www.instagram.com/cmmofficial",
    "https://www.tiktok.com/@cmmofficial",
    "https://open.spotify.com/artist/cmmofficial",
],
```

### **4. อัพเดท Twitter Handle** (smile/smile/seo.py:56-58)
```python
DEFAULT_TWITTER = {
    'card': 'summary_large_image',
    'site': '@YourTwitterHandle',  # เปลี่ยนเป็น Twitter จริง
    'creator': '@YourTwitterHandle',
}
```

---

## 📝 วิธีใช้งาน SEO ในแต่ละหน้า

### **1. ใช้ค่า Default (ไม่ต้องทำอะไร)**
Template จะใช้ค่า SEO default โดยอัตโนมัติ

### **2. Custom SEO สำหรับหน้าเฉพาะ**
ใน view function (pages/views.py):
```python
def artist_page(request, artist_name):
    context = {
        'SEO_META': {
            'title': f'{artist_name} | Crystal Music & Media',
            'description': f'ชมผลงานและเพลงจาก {artist_name} ศิลปินค่าย CMM',
            'keywords': f'{artist_name}, CMM, Thai Pop, เพลงไทย',
        },
        'SEO_OG': {
            'image': f'/static/images/artists/{artist_name}.jpg',
        },
    }
    return render(request, 'artist.html', context)
```

### **3. เพิ่ม Breadcrumb**
```python
from smile.seo import generate_breadcrumb_schema

breadcrumb = generate_breadcrumb_schema([
    {'name': 'Home', 'url': '/'},
    {'name': 'Artists', 'url': '/artists/'},
    {'name': 'GIFTcyou', 'url': '/artists/giftcyou'},
])
context['BREADCRUMB_SCHEMA'] = breadcrumb
```

### **4. เพิ่ม Video Schema**
```python
from smile.seo import generate_video_schema

video_schema = generate_video_schema({
    'name': 'Thailand Dan Smile - Official MV',
    'description': 'เพลงใหม่ล่าสุดจาก Thailand Dan Smile',
    'thumbnail_url': 'https://img.youtube.com/vi/cIJQrqAHpZI/maxresdefault.jpg',
    'upload_date': '2025-01-01',
    'duration': 'PT3M45S',  # 3 นาที 45 วินาที
    'content_url': 'https://www.youtube.com/watch?v=cIJQrqAHpZI',
})
context['VIDEO_SCHEMA'] = video_schema
```

---

## 🔧 ทดสอบ SEO

### **1. ทดสอบ robots.txt**
```bash
curl http://localhost:8000/robots.txt
```

### **2. ทดสอบ sitemap.xml**
```bash
curl http://localhost:8000/sitemap.xml
```

### **3. ทดสอบ Meta Tags**
เปิด DevTools (F12) → Elements → ดูใน `<head>` section

### **4. ทดสอบกับเครื่องมือออนไลน์**
- **Google Rich Results Test**: https://search.google.com/test/rich-results
- **Facebook Sharing Debugger**: https://developers.facebook.com/tools/debug/
- **Twitter Card Validator**: https://cards-dev.twitter.com/validator
- **Google Search Console**: https://search.google.com/search-console

---

## 📊 Submit ไปยัง Search Engines

### **1. Google Search Console**
1. ไปที่ https://search.google.com/search-console
2. เพิ่มเว็บไซต์ของคุณ
3. Verify ownership
4. Submit sitemap: `https://yourdomain.com/sitemap.xml`

### **2. Bing Webmaster Tools**
1. ไปที่ https://www.bing.com/webmasters
2. เพิ่มเว็บไซต์
3. Submit sitemap

### **3. Social Media**
- **Facebook**: ใช้ Sharing Debugger เพื่อ refresh cache
- **Twitter**: ใช้ Card Validator เพื่อตรวจสอบ
- **LINE**: แชร์ URL ใน LINE แล้วดูว่า preview แสดงถูกต้องไหม

---

## 🎨 Social Media Image Guidelines

### **Open Graph Image (og:image)**
- ขนาดแนะนำ: **1200 x 630 pixels**
- Aspect ratio: 1.91:1
- ใช้ได้กับ: Facebook, LINE, LinkedIn, WhatsApp

### **Twitter Card Image**
- ขนาดแนะนำ: **1200 x 628 pixels**
- Aspect ratio: 1.91:1
- ใช้ได้กับ: Twitter, X

### **Square Image** (สำหรับ summary card)
- ขนาดแนะนำ: **800 x 800 pixels**
- Aspect ratio: 1:1

---

## 🌟 Best Practices

### **1. Title Tags**
- ความยาว: 50-60 ตัวอักษร
- รูปแบบ: `[Page Title] | [Brand Name]`
- ตัวอย่าง: `GIFTcyou - ศิลปินค่าย | Crystal Music & Media`

### **2. Meta Description**
- ความยาว: 150-160 ตัวอักษร
- เขียนให้น่าสนใจ มีคำกระตุ้นการคลิก (Call-to-Action)
- ใส่คีย์เวิร์ดสำคัญ

### **3. Keywords**
- ใช้ 10-15 keywords ที่เกี่ยวข้อง
- ผสมระหว่างภาษาไทยและภาษาอังกฤษ
- ใส่ชื่อศิลปิน, ประเภทธุรกิจ, บริการ

### **4. Image Alt Text**
- ใส่ alt attribute ให้รูปภาพทุกรูป
- เขียนอธิบายรูปภาพอย่างชัดเจน

### **5. URL Structure**
- ใช้ URL ที่อ่านง่าย (human-readable)
- ตัวอย่าง: `/artists/giftcyou` แทน `/artist?id=123`

---

## 🔄 การอัพเดท SEO

### **เพิ่ม Page ใหม่ใน Sitemap:**
แก้ไข `smile/smile/seo_views.py` (sitemap_xml function):
```python
urls = [
    {
        'loc': f'{seo.SITE_URL}/',
        'lastmod': today,
        'changefreq': 'daily',
        'priority': '1.0',
    },
    {
        'loc': f'{seo.SITE_URL}/artists/',
        'lastmod': today,
        'changefreq': 'weekly',
        'priority': '0.8',
    },
    # เพิ่มหน้าใหม่ที่นี่
]
```

---

## 📱 ตัวอย่างผลลัพธ์

### **Google Search Results:**
```
Crystal Music & Media | ค่ายเพลง MCN และทีมไลฟ์สตรีมมืออาชีพ
CMM - Crystal Music & Media ค่ายเพลงไทยสายแดนซ์ | ศิลปิน GIFTcyou,
Thailand Dan Smile, ShiOzzy | ทีมไลฟ์สดมืออาชีพ...
```

### **Facebook/LINE Share:**
[รูปภาพขนาดใหญ่ 1200x630]
**Crystal Music & Media | ค่ายเพลง MCN และทีมไลฟ์สตรีมมืออาชีพ**
CMM - Crystal Music & Media ค่ายเพลงไทยสายแดนซ์ | ศิลปิน GIFTcyou...

---

## 📞 Support

หากมีปัญหาหรือต้องการความช่วยเหลือเกี่ยวกับ SEO:
1. ตรวจสอบ Console logs สำหรับ errors
2. ใช้ Google Search Console เพื่อดู issues
3. Test meta tags ด้วย Facebook Debugger

---

**Last Updated:** 2025-10-16
**Version:** 1.0
