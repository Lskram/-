# ✅ Before Deploy Checklist - CMM Universal

## 🚨 สิ่งที่**ต้องทำ**ก่อน Deploy (CRITICAL)

### 1. ✅ รูปภาพ Open Graph (1200x630 px)
**Status:** ❌ ยังไม่มี
**ทำ:**
```bash
# สร้างรูปภาพสำหรับ Social Media sharing
# Location: smile/static/images/cmm-og-image.png
# ขนาด: 1200 x 630 pixels
# ใส่: โลโก้ CMM + ข้อความ "Crystal Music & Media"
```

**เครื่องมือแนะนำ:**
- Canva (ฟรี): https://www.canva.com
- Photoshop / Figma
- Template: https://www.figma.com/templates/og-image/

---

### 2. ✅ Favicon Icons
**Status:** ❌ ยังไม่มี
**ทำ:**
```bash
# สร้าง favicon หลายขนาด:
smile/static/images/
├── favicon.ico (16x16, 32x32, 48x48)
├── favicon-16x16.png
├── favicon-32x32.png
├── apple-touch-icon.png (180x180)
└── android-chrome-192x192.png
```

**เครื่องมือแนะนำ:**
- https://realfavicongenerator.net (สร้างครบทุกขนาด)

**เพิ่มใน black.html:**
```html
<link rel="icon" type="image/x-icon" href="{% static 'images/favicon.ico' %}">
<link rel="icon" type="image/png" sizes="32x32" href="{% static 'images/favicon-32x32.png' %}">
<link rel="icon" type="image/png" sizes="16x16" href="{% static 'images/favicon-16x16.png' %}">
<link rel="apple-touch-icon" sizes="180x180" href="{% static 'images/apple-touch-icon.png' %}">
<link rel="manifest" href="{% static 'images/site.webmanifest' %}">
```

---

### 3. ✅ Generate SECRET_KEY
**Status:** ⚠️ ต้องทำก่อน deploy
**ทำ:**
```bash
# รัน command นี้:
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

# Copy ค่าที่ได้ไปใส่ใน smile/.env:
SECRET_KEY=<ค่าที่ได้จากคำสั่งด้านบน>
```

---

### 4. ✅ ตั้งค่า .env สำหรับ Production
**Status:** ⚠️ ต้องทำก่อน deploy
**ทำ:**
```bash
cp smile/.env.example smile/.env

# แก้ไข smile/.env:
SECRET_KEY=<your-generated-secret-key>
DEBUG=False
ALLOWED_HOSTS=cmm-universal.com,www.cmm-universal.com
YOUTUBE_API_KEY=<your-actual-youtube-api-key>
```

---

### 5. ✅ อัพเดท Social Media URLs
**Status:** ⚠️ ต้องทำ
**ไฟล์:** `smile/smile/seo.py` (บรรทัด 70-76)

**แก้ไข:**
```python
"sameAs": [
    "https://www.youtube.com/@YourActualChannel",  # ← เปลี่ยนเป็น URL จริง
    "https://www.facebook.com/YourFacebookPage",   # ← เปลี่ยนเป็น URL จริง
    "https://www.instagram.com/youraccount",       # ← เปลี่ยนเป็น URL จริง
    "https://www.tiktok.com/@youraccount",         # ← เปลี่ยนเป็น URL จริง
    "https://open.spotify.com/artist/yourartist",  # ← เปลี่ยนเป็น URL จริง
],
```

---

### 6. ✅ SSL Certificate
**Status:** ⚠️ ต้องมีก่อน deploy
**ทำ:**
- ขอ SSL Certificate จาก hosting provider
- หรือใช้ Let's Encrypt (ฟรี): https://letsencrypt.org
- ตรวจสอบว่า `https://cmm-universal.com` ทำงาน

---

### 7. ✅ Database Migrations
**Status:** ⚠️ ต้องทำก่อน deploy
**ทำ:**
```bash
python smile/manage.py migrate
python smile/manage.py createsuperuser
```

---

### 8. ✅ Collect Static Files
**Status:** ⚠️ ต้องทำก่อน deploy
**ทำ:**
```bash
python smile/manage.py collectstatic --noinput
```

---

### 9. ✅ Security Check
**Status:** ⚠️ ต้องทำก่อน deploy
**ทำ:**
```bash
python smile/manage.py check --deploy
```

---

## 🎯 สิ่งที่**ควรทำ** (RECOMMENDED)

### 10. 📊 Google Analytics (GA4)
**Status:** ❌ ยังไม่มี
**ประโยชน์:** ติดตาม traffic, user behavior

**ทำ:**
1. สร้าง GA4 Property: https://analytics.google.com
2. Copy Measurement ID (G-XXXXXXXXXX)
3. เพิ่มใน `black.html` ก่อน `</head>`:

```html
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXXXXX');
</script>
```

---

### 11. 📈 Google Search Console
**Status:** ❌ ยังไม่มี
**ประโยชน์:** ติดตาม SEO performance, submit sitemap

**ทำ:**
1. ไปที่: https://search.google.com/search-console
2. Add Property: `cmm-universal.com`
3. Verify ownership (HTML tag หรือ DNS)
4. Submit sitemap: `https://cmm-universal.com/sitemap.xml`

**เพิ่ม Verification Tag ใน black.html:**
```html
<meta name="google-site-verification" content="your-verification-code">
```

---

### 12. 🔍 Meta Verification Tags
**Status:** ❌ ยังไม่มี
**ประโยชน์:** Verify ownership บน Facebook, Pinterest, etc.

**เพิ่มใน black.html:**
```html
<!-- Facebook Domain Verification -->
<meta name="facebook-domain-verification" content="your-code">

<!-- Pinterest Verification -->
<meta name="p:domain_verify" content="your-code">
```

---

### 13. 🎨 Custom Error Pages
**Status:** ❌ ยังไม่มี
**ประโยชน์:** UX ดีขึ้นเมื่อเกิด error

**สร้างไฟล์:**
```bash
smile/pages/templates/404.html
smile/pages/templates/500.html
```

**ตัวอย่าง 404.html:**
```html
{% load static %}
<!DOCTYPE html>
<html lang="th">
<head>
    <meta charset="UTF-8">
    <title>404 - Page Not Found | CMM</title>
    <style>
        body {
            background: #1a1a2e;
            color: white;
            font-family: Arial, sans-serif;
            text-align: center;
            padding: 100px;
        }
        h1 { font-size: 72px; margin: 0; }
        p { font-size: 24px; }
        a { color: #ff6b9d; text-decoration: none; }
    </style>
</head>
<body>
    <h1>404</h1>
    <p>ไม่พบหน้าที่คุณค้นหา</p>
    <a href="/">กลับหน้าหลัก</a>
</body>
</html>
```

**เพิ่มใน smile/smile/urls.py:**
```python
handler404 = 'pages.views.custom_404'
handler500 = 'pages.views.custom_500'
```

**เพิ่มใน pages/views.py:**
```python
def custom_404(request, exception):
    return render(request, '404.html', status=404)

def custom_500(request):
    return render(request, '500.html', status=500)
```

---

### 14. 🚀 Performance Optimization
**Status:** ⚠️ ควรทำ

**ทำ:**
```html
<!-- Lazy Loading สำหรับรูปภาพ -->
<img src="..." loading="lazy" alt="...">

<!-- Preconnect to external domains -->
<link rel="preconnect" href="https://www.youtube.com">
<link rel="preconnect" href="https://fonts.googleapis.com">

<!-- DNS Prefetch -->
<link rel="dns-prefetch" href="https://www.google-analytics.com">
```

---

### 15. 💾 Database Backup Strategy
**Status:** ❌ ยังไม่มี
**ประโยชน์:** กันข้อมูลหาย

**ทำ:**
```bash
# Manual backup
python smile/manage.py dumpdata > backup.json

# Automated backup (cron job)
0 2 * * * cd /path/to/project && python manage.py dumpdata > backup_$(date +\%Y\%m\%d).json
```

---

### 16. 📧 Email Configuration (Optional)
**Status:** ❌ ยังไม่มี
**ประโยชน์:** รับ error notifications

**เพิ่มใน smile/.env:**
```bash
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

**เพิ่มใน settings.py:**
```python
ADMINS = [('Admin', 'admin@cmm-universal.com')]
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
```

---

### 17. 🔔 Monitoring & Alerts
**Status:** ❌ ยังไม่มี
**แนะนำ:**
- **Sentry** (Error tracking): https://sentry.io
- **UptimeRobot** (Uptime monitoring): https://uptimerobot.com
- **New Relic** (Performance monitoring): https://newrelic.com

---

### 18. 📱 Progressive Web App (PWA)
**Status:** ❌ ยังไม่มี
**ประโยชน์:** ทำให้เว็บเหมือน app mobile

**สร้าง smile/static/images/site.webmanifest:**
```json
{
  "name": "Crystal Music & Media",
  "short_name": "CMM",
  "icons": [
    {
      "src": "/static/images/android-chrome-192x192.png",
      "sizes": "192x192",
      "type": "image/png"
    },
    {
      "src": "/static/images/android-chrome-512x512.png",
      "sizes": "512x512",
      "type": "image/png"
    }
  ],
  "theme_color": "#1a1a2e",
  "background_color": "#1a1a2e",
  "display": "standalone"
}
```

---

## 🧪 Testing Checklist

### ก่อน Deploy ต้องทดสอบ:
- [ ] หน้าเว็บโหลดได้ทุกหน้า
- [ ] YouTube video เล่นได้
- [ ] Comments โหลดได้
- [ ] Static files โหลดได้ (CSS, JS, images)
- [ ] Meta tags แสดงถูกต้อง (ดูใน DevTools)
- [ ] robots.txt accessible: `/robots.txt`
- [ ] sitemap.xml accessible: `/sitemap.xml`
- [ ] Responsive design ทำงานบน mobile
- [ ] HTTPS ทำงาน (ไม่มี mixed content warning)
- [ ] `python manage.py check --deploy` ผ่าน

### ทดสอบ SEO:
- [ ] Google Rich Results Test: https://search.google.com/test/rich-results
- [ ] Facebook Debugger: https://developers.facebook.com/tools/debug/
- [ ] Twitter Card Validator: https://cards-dev.twitter.com/validator
- [ ] PageSpeed Insights: https://pagespeed.web.dev

---

## 📝 สรุปสิ่งที่ต้องทำก่อน Deploy

### CRITICAL (ต้องทำ):
1. ✅ สร้างรูป Open Graph (1200x630)
2. ✅ สร้าง Favicon
3. ✅ Generate SECRET_KEY ใหม่
4. ✅ ตั้งค่า .env (DEBUG=False, ALLOWED_HOSTS)
5. ✅ อัพเดท Social Media URLs
6. ✅ SSL Certificate
7. ✅ Run migrations
8. ✅ Collect static files
9. ✅ Security check

### RECOMMENDED (ควรทำ):
10. ✅ Google Analytics
11. ✅ Google Search Console
12. ✅ Custom Error Pages (404, 500)
13. ✅ Performance Optimization
14. ✅ Database Backup

### OPTIONAL (ทำได้ถ้ามีเวลา):
15. ✅ Email configuration
16. ✅ Monitoring & Alerts (Sentry, UptimeRobot)
17. ✅ PWA manifest

---

**Last Updated:** 2025-10-16
**Project:** cmm-universal.com
**Status:** Ready for deployment after completing CRITICAL items
