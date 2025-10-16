# 📚 CMM Website - Documentation Index

เอกสารประกอบสำหรับโปรเจค Crystal Music & Media Website

**Last Updated:** 2025-10-16

---

## 📋 เอกสารทั้งหมด

### 🚀 Deployment & Operations

#### [DEPLOYMENT.md](DEPLOYMENT.md)
คู่มือการ Deploy เว็บไซต์ไปยัง Production Server
**สถานะ:** ✅ ใช้งานอยู่ (DigitalOcean + Cloudflare)

---

#### [SERVER_OPTIMIZATION_REPORT.md](SERVER_OPTIMIZATION_REPORT.md)
รายงานการทำความสะอาดและเพิ่มประสิทธิภาพ Server
**ผลลัพธ์:** Disk 58% → 40%, Free Space +8 GB
**สถานะ:** ✅ ดำเนินการแล้ว (2025-10-16)

---

### 🔍 SEO & Analytics

#### [SEO_GUIDE.md](SEO_GUIDE.md)
คู่มือการตั้งค่า SEO และ Analytics
**สถานะ:** ✅ Setup พื้นฐานเสร็จแล้ว

---

#### [YOUTUBE_API_SETUP.md](YOUTUBE_API_SETUP.md)
คู่มือการตั้งค่า YouTube Data API v3
**สถานะ:** ✅ ทำงานได้แล้ว (Real-time Comments)

---

### 📱 Mobile & UI/UX

#### [MOBILE_BOTTOM_SHEET_RESTORE.md](MOBILE_BOTTOM_SHEET_RESTORE.md)
คู่มือการกู้คืน Mobile Bottom Sheet UI
**สถานะ:** ✅ Deploy แล้ว (2025-10-16)

---

## 📋 ภาพรวมระบบ

เว็บไซต์นี้เป็นระบบจัดการคอนเทนต์สำหรับแสดงวิดีโอและโปรไฟล์แคสเตอร์ สร้างด้วย Django Framework

### ระบบหลักประกอบด้วย:
1. **ระบบแสดงวิดีโอแนะนำ** - แสดงวิดีโอจาก YouTube, TikTok, Facebook
2. **ระบบโปรไฟล์แคสเตอร์** - แสดงข้อมูลคน/ศิลปิน พร้อมลิงก์ social media
3. **ระบบจัดการประเภท** - แท็กประเภทวิดีโอและประเภทงาน
4. **Admin Panel** - จัดการข้อมูลทั้งหมดผ่าน Django Admin

---

## 📁 โครงสร้างโปรเจกต์

```
website-cmm-django/
│
├── smile/                          # โฟลเดอร์หลักของโปรเจกต์
│   ├── manage.py                   # ไฟล์รันเซิร์ฟเวอร์
│   │
│   ├── smile/                      # การตั้งค่าโปรเจกต์หลัก
│   │   ├── settings.py             # ⚙️ ตั้งค่าระบบ (Database, Apps, Static)
│   │   ├── urls.py                 # 🔗 กำหนด URL routes หลัก
│   │   └── wsgi.py / asgi.py       # สำหรับ deploy
│   │
│   ├── pages/                      # 📄 App หน้าเว็บหลัก
│   │   ├── views.py                # Logic การแสดงผล
│   │   ├── urls.py                 # URL routes ของ pages
│   │   ├── templates/              # ไฟล์ HTML templates
│   │   │   ├── black.html          # หน้าหลักแสดงวิดีโอ/แคสเตอร์
│   │   │   ├── rain.html           # หน้า Rain theme
│   │   │   └── sakura.html         # หน้า Sakura theme
│   │   │
│   │   └── static/pages/           # 📦 ไฟล์ Static (รูป/เสียง/วิดีโอ)
│   │       ├── profile/            # 🖼️ รูปโปรไฟล์
│   │       │   ├── Br.jpg
│   │       │   ├── CMM MEdia-Photoroom No BG.png
│   │       │   ├── GifC.jpg
│   │       │   └── Pit.jpg
│   │       ├── music/              # 🎵 ไฟล์เสียง
│   │       │   └── thailanddansmile_Music.MP3
│   │       └── videos/             # 🎬 วิดีโอพื้นหลัง
│   │           └── background.mp4
│   │
│   └── videos/                     # 🎥 App จัดการวิดีโอ
│       ├── models.py               # 📊 Database Models (ดูด้านล่าง)
│       ├── views.py                # Logic การแสดงผล
│       ├── urls.py                 # URL routes ของ videos
│       ├── admin.py                # ตั้งค่า Admin Panel
│       └── templates/videos/       # Templates สำหรับหน้าวิดีโอ
│           └── list.html
│
├── requirements.txt                # 📦 รายการ Python packages
├── .gitignore                      # Git ignore rules
└── z.readme/                       # 📖 เอกสารคู่มือ (ไฟล์นี้)
    └── README.md
```

---

## 🗄️ ระบบฐานข้อมูล (Database Models)

### 1. **TypeVideo** - ประเภทวิดีโอ
```
ตัวอย่าง: Cover, Live, Remix
```
- `slug`: รหัสย่อ (เช่น "cover")
- `name`: ชื่อเต็ม (เช่น "Cover")

### 2. **Job_type** - ประเภทงาน/บทบาท
```
ตัวอย่าง: Singer, Dancer, Reviewer
```
- `slug`: รหัสย่อ (เช่น "singer")
- `name`: ชื่อเต็ม (เช่น "Singer")

### 3. **Video_Recommended** - วิดีโอแนะนำ
```
เก็บข้อมูลวิดีโอจาก YouTube, TikTok, Facebook
```
- `title`: ชื่อเพลง/วิดีโอ
- `artist`: ศิลปิน
- `song_url`: ลิงก์ต้นทาง
- `thumbnail_url`: รูป Thumbnail
- `platform`: แพลตฟอร์ม (YouTube/TikTok/Facebook)
- `types`: ประเภทวิดีโอ (เชื่อมกับ TypeVideo แบบ Many-to-Many)

### 4. **Caster** - โปรไฟล์แคสเตอร์
```
โปรไฟล์คน/ศิลปิน พร้อม social media และรูปภาพแบบ Base64 Embedded
```
- `name`: ชื่อคน
- `image_url`: รูปโปรไฟล์ (เก็บแบบ Base64 Data URI - ไม่ต้องมีไฟล์แยก)
- `instagram_url`, `facebook_url`, `tiktok_url`: ลิงก์ social media
- `jobs`: ประเภทงาน (เชื่อมกับ Job_type แบบ Many-to-Many)
- `created_at`: วันที่สร้าง (ใช้สำหรับเรียงลำดับการแสดงผล)

---

## 🖼️ วิธีการจัดการรูปภาพ

### 🎯 รูปโปรไฟล์แคสเตอร์ (Caster Profile Images)

**ระบบใหม่**: รูปโปรไฟล์แคสเตอร์เก็บแบบ **Base64 Data URI** ในฐานข้อมูล - **ไม่ต้องมีไฟล์แยก**

#### ข้อดี:
- ✅ ย้ายฐานข้อมูลไปที่ไหนก็ได้ รูปไปด้วย
- ✅ ไม่ต้องจัดการไฟล์รูปแยก
- ✅ Backup database ครั้งเดียว ได้ทั้งข้อมูลและรูป

#### วิธีเปลี่ยนรูปโปรไฟล์แคสเตอร์:

**วิธีที่ 1: ใช้ Script Python (แนะนำ)**
```bash
# 1. เตรียมรูปใหม่ (เช่น /Users/dew-np/Desktop/รูปใหม่.jpg)
# 2. รัน Script
cd smile
python update_caster_images.py /path/to/รูป1.jpg /path/to/รูป2.jpg
```

**วิธีที่ 2: ใช้ Django Shell**
```bash
cd smile
python manage.py shell
```

```python
import base64
from videos.models import Caster

# อ่านรูปและแปลงเป็น Base64
def image_to_base64(image_path):
    with open(image_path, 'rb') as f:
        encoded = base64.b64encode(f.read()).decode('utf-8')
        return f"data:image/jpeg;base64,{encoded}"

# อัปเดตรูป Caster
caster = Caster.objects.get(name="GIFT C YOU")
caster.image_url = image_to_base64("/path/to/gift.jpg")
caster.save()
```

**วิธีที่ 3: ใช้ Django Admin**
1. เข้า http://127.0.0.1:8000/admin/
2. ไปที่ **Casters** → เลือก Caster ที่ต้องการแก้
3. แปลงรูปเป็น Base64 Data URI ก่อน (ใช้เว็บ https://base64.guru/converter/encode/image)
4. วาง Base64 string ลงในช่อง **Image URL**
5. กด Save

---

### 📁 Static Files (รูป/เสียง/วิดีโออื่นๆ)

ตำแหน่งไฟล์:
```
smile/pages/static/pages/
├── profile/            # 🖼️ รูปอื่นๆ (ไม่ใช่ Caster)
│   ├── Br.jpg
│   └── CMM MEdia-Photoroom No BG.png
├── music/              # 🎵 ไฟล์เสียง
│   └── thailanddansmile_Music.MP3
└── videos/             # 🎬 วิดีโอพื้นหลัง
    └── background.mp4
```

#### วิธีแทนที่ไฟล์ Static:
1. ไปที่โฟลเดอร์ที่ต้องการ
2. **แทนที่ไฟล์เดิม** (ใช้ชื่อเดิม)
3. **ไม่ต้องแก้ไขโค้ด**

```bash
# ตัวอย่าง: เปลี่ยนเพลงพื้นหลัง
cd smile/pages/static/pages/music/
rm thailanddansmile_Music.MP3
cp ~/Downloads/เพลงใหม่.mp3 thailanddansmile_Music.MP3
```

#### ชนิดไฟล์ที่รองรับ:
- **รูป**: `.jpg`, `.jpeg`, `.png`, `.gif`
- **เสียง**: `.mp3`, `.wav`, `.ogg`
- **วิดีโอ**: `.mp4`, `.webm`

---

## 🔧 วิธีการ Update/แก้ไขระบบ

### 1. **แก้ไขเนื้อหาในหน้าเว็บ**
📁 ไฟล์: `smile/pages/templates/*.html`

```bash
# ตัวอย่าง: แก้ไขหน้า black.html
cd smile/pages/templates/
nano black.html  # หรือใช้ editor ที่ถนัด
```

### 2. **เพิ่ม/แก้ไขวิดีโอและแคสเตอร์**
ใช้ **Django Admin Panel**:

```bash
# รันเซิร์ฟเวอร์
cd smile
python manage.py runserver

# เข้า Admin: http://127.0.0.1:8000/admin/
# Username/Password: (ตามที่สร้าง superuser)
```

ในหน้า Admin สามารถ:
- เพิ่ม/ลบ/แก้ไข **Video Recommended** (วิดีโอแนะนำ)
- เพิ่ม/ลบ/แก้ไข **Caster** (โปรไฟล์แคสเตอร์)
- จัดการ **TypeVideo** (ประเภทวิดีโอ)
- จัดการ **Job_type** (ประเภทงาน)

**หน้าทดสอบ Debug:**
- หน้าทดสอบรูป Caster: http://127.0.0.1:8000/test-images/

### 3. **แก้ไข Logic การทำงาน**
📁 ไฟล์: `smile/pages/views.py` หรือ `smile/videos/views.py`

```python
# ตัวอย่าง: เปลี่ยนวิธีเรียงวิดีโอ
def black_page(request):
    videos = Video_Recommended.objects.all().order_by('-id')  # ใหม่ล่าสุด
    # เปลี่ยนเป็น
    videos = Video_Recommended.objects.all().order_by('title')  # เรียงตามชื่อ
```

### 4. **แก้ไข Database Structure**
📁 ไฟล์: `smile/videos/models.py`

หลังแก้ไข models ต้องรัน:
```bash
cd smile
python manage.py makemigrations    # สร้างไฟล์ migration
python manage.py migrate           # อัปเดต database
```

### 5. **เปลี่ยนไฟล์เสียง/วิดีโอพื้นหลัง**
```bash
# เสียง
cd smile/pages/static/pages/music/
# แทนที่: thailanddansmile_Music.MP3

# วิดีโอพื้นหลัง
cd smile/pages/static/pages/videos/
# แทนที่: background.mp4
```

### 6. **เพิ่ม/ลด Apps**
📁 ไฟล์: `smile/smile/settings.py`

```python
INSTALLED_APPS = [
    'django.contrib.admin',
    # ... apps อื่นๆ ...
    'pages',          # App หน้าเว็บ
    'videos',         # App วิดีโอ
    # 'new_app',      # เพิ่ม app ใหม่ตรงนี้
]
```

---

## 🚀 การรันระบบ

### ติดตั้ง Dependencies ครั้งแรก:
```bash
# 1. สร้าง Virtual Environment (แนะนำ)
python -m venv venv
source venv/bin/activate          # Mac/Linux
# หรือ venv\Scripts\activate     # Windows

# 2. ติดตั้ง packages
pip install -r requirements.txt

# 3. สร้าง Database (ครั้งแรก)
cd smile
python manage.py migrate

# 4. สร้าง Superuser (สำหรับเข้า Admin)
python manage.py createsuperuser
```

### รันเซิร์ฟเวอร์:
```bash
cd smile
python manage.py runserver

# เปิดเบราว์เซอร์:
# - หน้าหลัก: http://127.0.0.1:8000/
# - Admin: http://127.0.0.1:8000/admin/
```

### Auto-Reload (พัฒนาง่ายขึ้น):
ระบบติดตั้ง `django-browser-reload` แล้ว - **เบราว์เซอร์จะ refresh อัตโนมัติ**เมื่อแก้ไขโค้ด

---

## 📝 เคล็ดลับเพิ่มเติม

### ตรวจสอบ Static Files:
```bash
# ดูรายการไฟล์ทั้งหมด
find smile/pages/static -type f

# ค้นหารูปที่ใช้ใน templates
grep -r "static 'pages/" smile/pages/templates/
```

### Git Workflow:
```bash
# เช็คสถานะ
git status

# Commit การเปลี่ยนแปลง
git add .
git commit -m "update: แก้ไขรูปโปรไฟล์"

# Push ขึ้น GitHub
git push origin dev-website-v.1
```

### Debug เมื่อมีปัญหา:
1. **รูป Caster ไม่โชว์**:
   - เช็คว่า template ใช้ `{{ caster.image_url|safe }}` (ต้องมี `|safe` filter)
   - เช็คว่า image_url เป็น Base64 Data URI (`data:image/jpeg;base64,...`)
   - ลองเปิด http://127.0.0.1:8000/test-images/ เพื่อ debug
2. **Static files ไม่โชว์**: ลอง `python manage.py collectstatic`
3. **เปลี่ยนไม่โชว์**: ลอง clear cache เบราว์เซอร์ (Cmd+Shift+R / Ctrl+Shift+R)
4. **Error 500**: เช็ค `DEBUG = True` ใน `settings.py` แล้วดู error log
5. **YouTube video หายหลัง F5**: ระบบแก้ไขแล้ว (มี fallback mechanism)

---

## 📞 สรุปแบบเข้าใจง่าย

| สิ่งที่ต้องการทำ | ไฟล์/โฟลเดอร์ที่ต้องแก้ | วิธีการ |
|------------------|------------------------|---------|
| **เปลี่ยนรูป Caster** | Database + Script | รัน `update_caster_images.py` หรือใช้ Django Shell |
| **เปลี่ยน Static Files** | `smile/pages/static/pages/` | แทนที่ไฟล์รูป/เสียง/วิดีโอ (ใช้ชื่อเดิม) |
| **แก้ไขหน้าเว็บ** | `smile/pages/templates/*.html` | แก้ไข HTML/CSS/JavaScript |
| **เพิ่มวิดีโอ** | ใช้ Django Admin | เข้า `/admin/` → "Video Recommended" |
| **เพิ่ม/แก้ Caster** | ใช้ Django Admin | เข้า `/admin/` → "Casters" |
| **เปลี่ยนเพลงพื้นหลัง** | `smile/pages/static/pages/music/` | แทนที่ไฟล์ .MP3 |
| **แก้ไข Database** | `smile/videos/models.py` | แก้ไขแล้วรัน `makemigrations` + `migrate` |
| **เปลี่ยน Logic** | `smile/pages/views.py` | แก้ไขฟังก์ชัน Python |
| **Debug รูป Caster** | เปิดหน้าทดสอบ | http://127.0.0.1:8000/test-images/ |

---

## 🔥 Recent Updates (2025-10-16)

### ✅ Fixed Issues:
1. **YouTube video disappearing after F5 refresh**
   - Added fallback mechanism to initialize YouTube IFrame API
   - File: `pages/templates/black.html` (lines 1052-1064)
   - Video player now works consistently after page refresh

2. **Caster profile images embedded as Base64**
   - Images stored in database as Base64 Data URI
   - No separate image files needed
   - Portable across database migrations
   - File: `update_caster_images.py` (utility script)

3. **Image display issue fixed**
   - Added `|safe` filter to templates
   - Files: `mid-low.html`, `test_images.html`

### 🛠️ Tools Added:
- **update_caster_images.py** - Convert and embed images as Base64
- **test_images.html** - Debug page for Caster image display

---

**สร้างเมื่อ:** 2025-10-15
**อัปเดตล่าสุด:** 2025-10-16
**Project:** Thailand Dan Smile - Django Website
**Version:** 1.1
