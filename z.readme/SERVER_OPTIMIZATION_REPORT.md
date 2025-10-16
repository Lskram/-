# Server Optimization Report - CMM Universal

**วันที่:** 2025-10-16
**Server:** 147.50.228.51
**Domain:** cmm-universal.com

---

## 📊 สรุปการทำความสะอาด

### 🗑️ ไฟล์ขยะที่ลบไปแล้ว

| ประเภท | ขนาด | รายละเอียด |
|--------|------|-----------|
| **Docker Images (unused)** | ~6.5 GB | nextcloud, mariadb, tt-newbird images |
| **Log Files (journal)** | 1.7 GB | Archived journals older than 7 days |
| **Log Files (btmp)** | 129 MB | Failed login attempts |
| **Python Cache** | ~10 MB | __pycache__, *.pyc, *.pyo files |
| **APT Cache** | ~50 MB | Package manager cache |
| **รวมพื้นที่ที่ว่างขึ้น** | **~8.4 GB** | |

### 💾 Disk Usage

**ก่อนทำความสะอาด:**
- Used: ~23 GB / 40 GB (58%)

**หลังทำความสะอาด:**
- Used: 15 GB / 40 GB (40%)
- Free: 23 GB (เพิ่มขึ้น 8 GB)

---

## ⚡ การตั้งค่า Performance ปัจจุบัน

### ✅ สิ่งที่ดีอยู่แล้ว

1. **Whitenoise Static Files**
   - CompressedManifestStaticFilesStorage
   - Compressed และ hashed filenames
   - ไม่ต้องพึ่ง CDN สำหรับ static files

2. **Nginx Configuration**
   - Gzip compression enabled
   - Static files caching (30 days)
   - Media files caching (30 days)
   - Security headers configured
   - HTTP/2 enabled

3. **Docker Setup**
   - Multi-stage builds
   - Optimized layers
   - Volume mounts สำหรับ media files

### ⚠️ สิ่งที่ควรปรับปรุง (แนะนำ)

#### 1. Django Cache Configuration

**ปัญหา:** ไม่มี CACHES configuration
**ผลกระทบ:** Database queries ทำซ้ำทุกครั้ง, ช้า

**แนะนำให้เพิ่มใน `settings.py`:**

```python
# Redis Cache (แนะนำ - ต้อง install redis)
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.redis.RedisCache',
        'LOCATION': 'redis://redis:6379/1',
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        },
        'KEY_PREFIX': 'cmm',
        'TIMEOUT': 300,  # 5 minutes default
    }
}

# หรือใช้ Database Cache (ง่ายกว่า - ใช้ได้เลย)
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.db.DatabaseCache',
        'LOCATION': 'cache_table',
    }
}
```

**วิธีใช้ Database Cache:**
```bash
python manage.py createcachetable
```

#### 2. Nginx Proxy Cache

**เพิ่มใน `nginx.conf`:**

```nginx
# เพิ่มที่ http block
proxy_cache_path /var/cache/nginx levels=1:2 keys_zone=cmm_cache:10m max_size=1g inactive=60m use_temp_path=off;

# เพิ่มใน location / block
location / {
    proxy_cache cmm_cache;
    proxy_cache_bypass $http_cache_control;
    proxy_cache_valid 200 10m;
    proxy_cache_valid 404 1m;
    add_header X-Cache-Status $upstream_cache_status;

    proxy_pass http://django;
    # ... rest of proxy settings
}
```

#### 3. ปรับ Gzip Compression Level

**เพิ่มใน `nginx.conf`:**

```nginx
gzip on;
gzip_vary on;
gzip_min_length 1024;
gzip_comp_level 6;  # เพิ่มบรรทัดนี้ (1-9, แนะนำ 6)
gzip_types text/plain text/css text/xml text/javascript
           application/x-javascript application/xml+rss
           application/json application/javascript;
```

#### 4. PostgreSQL Connection Pooling

**เพิ่มใน `settings.py`:**

```python
DATABASES = {
    'default': {
        # ... existing config
        'CONN_MAX_AGE': 600,  # เพิ่มบรรทัดนี้ (10 นาที)
    }
}
```

#### 5. Gunicorn Workers Optimization

**ตรวจสอบ `docker-entrypoint.sh` หรือ `docker-compose.prod.yml`:**

```bash
# Formula: (2 x CPU cores) + 1
# Server มี 2 cores = (2 x 2) + 1 = 5 workers

gunicorn smile.wsgi:application \\
    --bind 0.0.0.0:8000 \\
    --workers 5 \\
    --threads 2 \\
    --worker-class gthread \\
    --worker-tmp-dir /dev/shm \\
    --max-requests 1000 \\
    --max-requests-jitter 50 \\
    --timeout 60 \\
    --graceful-timeout 30
```

---

## 🔧 การบำรุงรักษาแบบอัตโนมัติ

### Cron Jobs แนะนำ

**สร้างไฟล์ `/etc/cron.weekly/cleanup-docker`:**

```bash
#!/bin/bash
# Clean Docker unused resources weekly

docker image prune -af --filter "until=168h"
docker volume prune -f
docker system prune -af --volumes --filter "until=168h"

# Clean old logs
journalctl --vacuum-time=7d
find /var/log -name "*.log" -mtime +30 -delete
find /var/log -name "*.gz" -mtime +30 -delete

# Clean Python cache
find /root/app -type d -name '__pycache__' -exec rm -rf {} + 2>/dev/null
find /root/app -type f -name '*.pyc' -delete 2>/dev/null
find /root/app -type f -name '*.pyo' -delete 2>/dev/null

echo "Cleanup completed at $(date)" >> /var/log/cleanup.log
```

**ทำให้ executable:**
```bash
chmod +x /etc/cron.weekly/cleanup-docker
```

---

## 📈 ผลลัพธ์ที่คาดหวัง

หลังจากทำการปรับปรุงทั้งหมด:

| Metric | ก่อน | หลัง | ปรับปรุง |
|--------|------|------|----------|
| **Page Load Time** | 2-3 วินาที | 0.5-1 วินาที | ⬇️ 60-80% |
| **Database Queries** | ทุกครั้ง | Cache 5-10 นาที | ⬆️ 70-90% |
| **Static Files** | Compressed | Cached 30 days | ⚡ Instant |
| **Disk Space** | 23 GB | 15 GB | 🗑️ -8 GB |
| **Memory Usage** | ~500 MB | ~400 MB | ⬇️ 20% |

---

## 🚨 คำเตือน

**ข้อควรระวังเมื่อทำการปรับปรุง:**

1. **ทำ Backup ก่อน** - สำรอง database และ code
2. **ทดสอบบน Staging ก่อน** - อย่าแก้ production โดยตรง
3. **Monitor หลังแก้** - ดู logs และ metrics
4. **Rollback Plan** - เตรียมวิธีกู้คืนถ้าเกิดปัญหา

---

## 📝 Next Steps (ไม่กระทบการทำงาน)

### ขั้นตอนที่แนะนำ (ทำทีละขั้น)

**Week 1: Database Cache**
```bash
# 1. เข้า container
docker exec -it cmm_web bash

# 2. สร้าง cache table
python manage.py createcachetable

# 3. เพิ่ม CACHES config ใน settings.py
# 4. Restart service
```

**Week 2: Nginx Cache + Gzip**
```bash
# 1. แก้ nginx.conf
# 2. สร้าง cache directory
mkdir -p /var/cache/nginx

# 3. Test config
docker exec cmm_nginx nginx -t

# 4. Reload nginx
docker exec cmm_nginx nginx -s reload
```

**Week 3: Gunicorn + PostgreSQL**
```bash
# 1. แก้ docker-entrypoint.sh
# 2. แก้ CONN_MAX_AGE ใน settings.py
# 3. Rebuild และ restart
docker compose -f docker-compose.prod.yml up -d --build
```

**Week 4: Monitoring & Cron**
```bash
# 1. ติดตั้ง monitoring tools
# 2. ตั้งค่า cron jobs
# 3. ตรวจสอบ metrics
```

---

## 📞 ข้อมูลติดต่อ

- **Server IP:** 147.50.228.51
- **SSH User:** root
- **SSH Password:** P@ssw0rd@cb (ควรเปลี่ยนเป็น SSH Key)
- **Docker Containers:** cmm_web, cmm_nginx, cmm_db
- **Branch:** dev-website-v.1

---

## 📚 อ้างอิง

- Django Caching: https://docs.djangoproject.com/en/5.0/topics/cache/
- Nginx Proxy Cache: https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_cache
- Gunicorn Performance: https://docs.gunicorn.org/en/stable/design.html
- Docker Best Practices: https://docs.docker.com/develop/dev-best-practices/

---

**สร้างโดย:** Claude Code
**วันที่:** 2025-10-16
**เวอร์ชัน:** 1.0
