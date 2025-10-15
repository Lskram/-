# 🎵 Thailand Dan Smile - คู่มือใช้งานระบบ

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
โปรไฟล์คน/ศิลปิน พร้อม social media
```
- `name`: ชื่อคน
- `image_url`: รูปโปรไฟล์
- `instagram_url`, `facebook_url`, `tiktok_url`: ลิงก์ social media
- `jobs`: ประเภทงาน (เชื่อมกับ Job_type แบบ Many-to-Many)

---

## 🖼️ วิธีการปรับแก้รูปภาพ

### ตำแหน่งไฟล์รูปภาพ:
```
smile/pages/static/pages/profile/
```

### ขั้นตอนการเปลี่ยนรูปภาพ:

#### **วิธีที่ 1: แทนที่ไฟล์เดิม (แนะนำ)**
1. ไปที่โฟลเดอร์ `smile/pages/static/pages/profile/`
2. **ลบหรือเปลี่ยนชื่อ**ไฟล์รูปเดิม (เช่น `Br.jpg`, `Pit.jpg`)
3. **วางรูปใหม่**ลงในโฟลเดอร์ **ใช้ชื่อเดิม**
4. **ไม่ต้องแก้ไขโค้ด** - ระบบจะใช้รูปใหม่อัตโนมัติ

```bash
# ตัวอย่าง
cd smile/pages/static/pages/profile/
rm Br.jpg                          # ลบรูปเดิม
cp ~/Downloads/รูปใหม่.jpg Br.jpg  # วางรูปใหม่ (ชื่อเดิม)
```

#### **วิธีที่ 2: เพิ่มรูปใหม่**
1. วางไฟล์รูปใหม่ในโฟลเดอร์ `profile/`
2. **แก้ไขไฟล์ Template** ที่ใช้รูป (เช่น `black.html`)
3. เปลี่ยนชื่อไฟล์ในโค้ด:

```html
<!-- เดิม -->
<img src="{% static 'pages/profile/Br.jpg' %}" alt="Profile">

<!-- ใหม่ -->
<img src="{% static 'pages/profile/รูปใหม่.jpg' %}" alt="Profile">
```

### ชนิดรูปที่รองรับ:
- `.jpg` / `.jpeg` - รูปทั่วไป
- `.png` - รูปพื้นหลังโปร่งใส (เช่น CMM Media Logo)
- `.gif` - รูปเคลื่อนไหว

---

## 🔧 วิธีการ Update/แก้ไขระบบ

### 1. **แก้ไขเนื้อหาในหน้าเว็บ**
📁 ไฟล์: `smile/pages/templates/*.html`

```bash
# ตัวอย่าง: แก้ไขหน้า black.html
cd smile/pages/templates/
nano black.html  # หรือใช้ editor ที่ถนัด
```

### 2. **เพิ่ม/แก้ไขวิดีโอ**
ใช้ **Django Admin Panel**:

```bash
# รันเซิร์ฟเวอร์
cd smile
python manage.py runserver

# เข้า Admin: http://127.0.0.1:8000/admin/
# Username/Password: (ตามที่สร้าง superuser)
```

ในหน้า Admin สามารถ:
- เพิ่ม/ลบ/แก้ไข **Video Recommended**
- เพิ่ม/ลบ/แก้ไข **Caster**
- จัดการ **TypeVideo** และ **Job_type**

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
1. **รูปไม่โชว์**: เช็ค path ใน template และตรวจสอบชื่อไฟล์ตรงกัน
2. **เปลี่ยนไม่โชว์**: ลอง clear cache เบราว์เซอร์ (Ctrl+Shift+R)
3. **Error 500**: เช็ค `DEBUG = True` ใน `settings.py` แล้วดู error log

---

## 📞 สรุปแบบเข้าใจง่าย

| สิ่งที่ต้องการทำ | ไฟล์/โฟลเดอร์ที่ต้องแก้ | วิธีการ |
|------------------|------------------------|---------|
| **เปลี่ยนรูปโปรไฟล์** | `smile/pages/static/pages/profile/` | แทนที่ไฟล์รูป (ใช้ชื่อเดิม) |
| **แก้ไขหน้าเว็บ** | `smile/pages/templates/*.html` | แก้ไข HTML/CSS |
| **เพิ่มวิดีโอ** | ใช้ Django Admin | เข้า `/admin/` แล้วเพิ่มใน "Video Recommended" |
| **เปลี่ยนเพลงพื้นหลัง** | `smile/pages/static/pages/music/` | แทนที่ไฟล์ .MP3 |
| **แก้ไข Database** | `smile/videos/models.py` | แก้ไขแล้วรัน `makemigrations` + `migrate` |
| **เปลี่ยน Logic** | `smile/pages/views.py` | แก้ไขฟังก์ชัน Python |

---

**สร้างเมื่อ:** 2025-10-15
**Project:** Thailand Dan Smile - Django Website
**Version:** 1.0
