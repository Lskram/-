# 🎬 วิธีการสร้าง YouTube Data API Key (คู่มือภาษาไทย)

## 📋 ขั้นตอนการสร้าง API Key

### 1️⃣ เข้าสู่ Google Cloud Console
1. เปิดเว็บเบราว์เซอร์ไปที่ https://console.cloud.google.com/
2. ล็อกอินด้วย Google Account ของคุณ

### 2️⃣ สร้าง Project ใหม่ (ถ้ายังไม่มี)
1. คลิกที่ **"Select a project"** ด้านบนซ้าย
2. คลิก **"NEW PROJECT"**
3. ตั้งชื่อ Project เช่น `"my-youtube-api-project"`
4. คลิก **"CREATE"**
5. รอสักครู่ให้ระบบสร้าง Project เสร็จ

### 3️⃣ เปิดใช้งาน YouTube Data API v3
1. ไปที่ **APIs & Services** > **Library**
   - หรือเปิดลิงก์ตรง: https://console.cloud.google.com/apis/library
2. ค้นหา `"YouTube Data API v3"`
3. คลิกที่ **YouTube Data API v3**
4. คลิกปุ่ม **"ENABLE"** สีน้ำเงิน
5. รอสักครู่ให้ระบบเปิดใช้งาน API

### 4️⃣ สร้าง API Key
1. ไปที่ **APIs & Services** > **Credentials**
   - หรือเปิดลิงก์ตรง: https://console.cloud.google.com/apis/credentials
2. คลิกปุ่ม **"+ CREATE CREDENTIALS"** ด้านบน
3. เลือก **"API key"**
4. ระบบจะสร้าง API Key ให้อัตโนมัติ แล้วแสดง popup
5. **คัดลอก API Key** ไปเก็บไว้ที่ปลอดภัย (จะเป็นรูปแบบ `AIzaSy...`)

### 5️⃣ จำกัดการใช้งาน API Key (แนะนำ - เพื่อความปลอดภัย)
1. คลิก **"RESTRICT KEY"** ใน popup (หรือคลิกที่ API Key ที่สร้างไว้)
2. ในหน้า **API restrictions**:
   - เลือก **"Restrict key"**
   - เลือกเฉพาะ **"YouTube Data API v3"**
3. ในหน้า **Application restrictions** (ถ้าต้องการ):
   - เลือก **"HTTP referrers (web sites)"**
   - เพิ่ม `http://localhost:8000/*` สำหรับ development
   - เพิ่ม `https://yourdomain.com/*` สำหรับ production
4. คลิก **"SAVE"**

---

## ⚙️ นำ API Key มาใช้งานใน Django

### 1️⃣ เปิดไฟล์ `smile/smile/settings.py`
```bash
cd /Users/dew-np/Documents/GitHub/website-cmm-django/smile
code smile/settings.py  # หรือเปิดด้วย text editor ที่คุณใช้
```

### 2️⃣ แก้ไขบรรทัดที่ 132
ค้นหาบรรทัดนี้:
```python
YOUTUBE_API_KEY = ''  # ใส่ API Key ของคุณที่นี่
```

เปลี่ยนเป็น:
```python
YOUTUBE_API_KEY = 'AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXX'  # วาง API Key ที่คัดลอกไว้
```

### 3️⃣ บันทึกไฟล์และ Restart Server
```bash
# กด Ctrl+C ใน Terminal ที่รัน Django server
# จากนั้นรันใหม่:
python manage.py runserver
```

---

## 🧪 ทดสอบ API

### วิธีที่ 1: เปิดเว็บเบราว์เซอร์
```
http://127.0.0.1:8000/
```
- ดูที่กล่องซ้ายควรจะแสดง YouTube comments จาก API
- ถ้ายังเป็น Mock UI หรือขึ้น Error ให้ดูที่ Console (F12)

### วิธีที่ 2: ทดสอบ API โดยตรง
```
http://127.0.0.1:8000/api/youtube-comments/?video_id=cIJQrqAHpZI
```
- ควรจะแสดง JSON ที่มี comments ข้อมูลจริงจาก YouTube

---

## ❌ แก้ไขปัญหาที่พบบ่อย

### 1. Error: "YouTube API Key not configured"
**สาเหตุ:** ไม่ได้ใส่ API Key ใน settings.py
**วิธีแก้:**
```python
# ตรวจสอบว่า settings.py มี API Key แล้ว
YOUTUBE_API_KEY = 'AIzaSy...'  # ต้องไม่เป็นค่าว่าง ''
```

### 2. Error: "API_KEY_INVALID" หรือ "Permission denied"
**สาเหตุ:** API Key ผิดหรือไม่ได้เปิดใช้งาน YouTube Data API v3
**วิธีแก้:**
- ตรวจสอบว่าคัดลอก API Key ถูกต้อง (ไม่มีช่องว่างหน้า-หลัง)
- ตรวจสอบว่าได้เปิดใช้งาน YouTube Data API v3 แล้ว (ขั้นตอนที่ 3)

### 3. Error: "Quota exceeded"
**สาเหตุ:** ใช้ API เกิน Quota วันละ 10,000 units (Free tier)
**วิธีแก้:**
- รอจนถึงวันถัดไป (Quota จะ reset เที่ยงคืน Pacific Time)
- หรือเพิ่ม Billing account เพื่อขยาย Quota

### 4. Error: "ModuleNotFoundError: No module named 'requests'"
**สาเหตุ:** ไม่ได้ติดตั้ง library `requests`
**วิธีแก้:**
```bash
pip install requests
```

### 5. Server ไม่ทำงาน หรือ Port 8000 ถูกใช้งานอยู่
**วิธีแก้:**
```bash
# Kill process ที่ใช้ port 8000
lsof -ti:8000 | xargs kill -9

# หรือใช้ port อื่น
python manage.py runserver 8001
```

---

## 💡 เคล็ดลับ

### ✅ ความปลอดภัย
- **อย่า commit API Key** ลง Git!
- ใช้ `.env` file สำหรับเก็บ API Key:
  ```python
  # ติดตั้ง python-decouple
  pip install python-decouple

  # ใน settings.py
  from decouple import config
  YOUTUBE_API_KEY = config('YOUTUBE_API_KEY', default='')

  # สร้างไฟล์ .env
  YOUTUBE_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXX

  # เพิ่ม .env ใน .gitignore
  echo ".env" >> .gitignore
  ```

### ✅ Quota Management
- **1 การดึง comments** ใช้ประมาณ **3-5 units**
- **Free tier** มี **10,000 units/day**
- ดังนั้นสามารถดึง comments ได้ประมาณ **2,000-3,000 ครั้ง/วัน**
- แนะนำให้ใช้ **caching** เพื่อลด API calls:
  ```python
  from django.core.cache import cache

  def get_youtube_comments(request):
      video_id = request.GET.get('video_id', 'cIJQrqAHpZI')
      cache_key = f'youtube_comments_{video_id}'

      # ลองดึงจาก cache ก่อน
      cached_data = cache.get(cache_key)
      if cached_data:
          return JsonResponse(cached_data)

      # ถ้าไม่มีใน cache ให้ดึงจาก API
      # ... เรียก YouTube API ...

      # เก็บใน cache 15 นาที
      cache.set(cache_key, response_data, 60 * 15)
      return JsonResponse(response_data)
  ```

### ✅ การตรวจสอบ Quota ที่เหลือ
1. เข้าไปที่ https://console.cloud.google.com/apis/api/youtube.googleapis.com/quotas
2. ดูจำนวน **Queries per day** ที่ใช้ไปแล้ว

---

## 📚 อ้างอิง
- [YouTube Data API v3 Official Docs](https://developers.google.com/youtube/v3)
- [Google Cloud Console](https://console.cloud.google.com/)
- [API Key Best Practices](https://cloud.google.com/docs/authentication/api-keys)

---

## 🎉 สำเร็จ!
ตอนนี้คุณสามารถดึง YouTube comments มาแสดงในเว็บไซต์ของคุณได้แล้ว! 🚀
