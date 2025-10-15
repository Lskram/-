# 🌐 DNS Setup Guide - cmm-universal.com

## 📋 ภาพรวม DNS Configuration

เอกสารนี้อธิบายวิธีการตั้งค่า DNS สำหรับเว็บไซต์ **cmm-universal.com** กับ hosting providers ต่างๆ

---

## 🎯 DNS Records ที่ต้องตั้งค่า

### **A Records** (สำหรับ Domain หลัก)
```
Type: A
Name: @
Value: <IP-Address-ของ-Server>
TTL: 3600 (1 hour)

Type: A
Name: www
Value: <IP-Address-ของ-Server>
TTL: 3600
```

### **CNAME Records** (ถ้าใช้ CDN หรือ Load Balancer)
```
Type: CNAME
Name: www
Value: cmm-universal.com
TTL: 3600
```

### **TXT Records** (สำหรับ Verification)
```
Type: TXT
Name: @
Value: "v=spf1 include:_spf.google.com ~all"  (ถ้าใช้ Google Workspace)
TTL: 3600

Type: TXT
Name: @
Value: "google-site-verification=<your-verification-code>"
TTL: 3600
```

### **MX Records** (ถ้าใช้ Email)
```
Type: MX
Name: @
Priority: 1
Value: aspmx.l.google.com  (ถ้าใช้ Gmail)
TTL: 3600

Type: MX
Name: @
Priority: 5
Value: alt1.aspmx.l.google.com
TTL: 3600
```

---

## 🏢 Hosting Providers - DNS Configuration

### **1. Vercel** (แนะนำ - ง่ายที่สุด)

#### ขั้นตอน:
1. **Deploy to Vercel:**
   ```bash
   npm install -g vercel
   vercel login
   vercel
   ```

2. **Add Domain ใน Vercel Dashboard:**
   - ไปที่ Project → Settings → Domains
   - เพิ่ม: `cmm-universal.com`
   - Vercel จะให้ DNS records

3. **ตั้งค่า DNS ที่ Domain Registrar:**
   ```
   Type: A
   Name: @
   Value: 76.76.21.21  (Vercel IP)

   Type: CNAME
   Name: www
   Value: cname.vercel-dns.com
   ```

4. **SSL Certificate:**
   - Vercel จะสร้าง SSL ให้อัตโนมัติ (Let's Encrypt)

---

### **2. Railway** (แนะนำ - รองรับ Django ดี)

#### ขั้นตอน:
1. **Deploy to Railway:**
   - เชื่อม GitHub repository
   - Railway จะ auto-detect Django

2. **Add Domain:**
   - ไปที่ Project → Settings → Domains
   - เพิ่ม custom domain: `cmm-universal.com`
   - Railway จะให้ CNAME target

3. **ตั้งค่า DNS:**
   ```
   Type: CNAME
   Name: @
   Value: <your-app>.up.railway.app

   Type: CNAME
   Name: www
   Value: <your-app>.up.railway.app
   ```

---

### **3. DigitalOcean App Platform**

#### ขั้นตอน:
1. **Create App:**
   - เชื่อม GitHub repository
   - เลือก Region: Singapore (ใกล้ไทยที่สุด)

2. **Add Domain:**
   - ไปที่ Settings → Domains
   - Add: `cmm-universal.com`

3. **ตั้งค่า DNS:**
   ```
   Type: A
   Name: @
   Value: <DigitalOcean-IP>

   Type: CNAME
   Name: www
   Value: <your-app>.ondigitalocean.app
   ```

4. **SSL Certificate:**
   - Let's Encrypt (ฟรี) - Auto-provisioned

---

### **4. Heroku**

#### ขั้นตอน:
1. **Deploy to Heroku:**
   ```bash
   heroku login
   heroku create cmm-universal
   git push heroku main
   ```

2. **Add Domain:**
   ```bash
   heroku domains:add cmm-universal.com
   heroku domains:add www.cmm-universal.com
   ```

3. **ตั้งค่า DNS:**
   ```
   Type: CNAME
   Name: @
   Value: <your-app>.herokudns.com

   Type: CNAME
   Name: www
   Value: <your-app>.herokudns.com
   ```

4. **SSL Certificate:**
   ```bash
   heroku certs:auto:enable
   ```

---

### **5. VPS (Ubuntu/Debian) + Nginx**

#### ขั้นตอน:

**1. เช่า VPS:**
- DigitalOcean Droplet: $6/month (1GB RAM)
- Vultr: $6/month
- Linode: $5/month
- AWS Lightsail: $5/month

**2. ตั้งค่า Server:**
```bash
# SSH เข้า VPS
ssh root@<your-vps-ip>

# Update system
apt update && apt upgrade -y

# Install dependencies
apt install python3-pip python3-venv nginx git -y

# Clone repository
cd /var/www
git clone https://github.com/yourusername/website-cmm-django.git
cd website-cmm-django

# Setup virtual environment
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Setup environment
cp smile/.env.example smile/.env
nano smile/.env  # แก้ไขค่าต่างๆ

# Run migrations
cd smile
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

**3. Setup Gunicorn Service:**
```bash
# สร้างไฟล์ /etc/systemd/system/cmm.service
[Unit]
Description=CMM Gunicorn daemon
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/website-cmm-django/smile
Environment="PATH=/var/www/website-cmm-django/.venv/bin"
ExecStart=/var/www/website-cmm-django/.venv/bin/gunicorn \
          --workers 3 \
          --bind unix:/var/www/website-cmm-django/smile/smile.sock \
          smile.wsgi:application

[Install]
WantedBy=multi-user.target
```

```bash
# Enable and start service
systemctl enable cmm
systemctl start cmm
systemctl status cmm
```

**4. Setup Nginx:**
```bash
# สร้างไฟล์ /etc/nginx/sites-available/cmm-universal.com
server {
    listen 80;
    server_name cmm-universal.com www.cmm-universal.com;

    location = /favicon.ico { access_log off; log_not_found off; }

    location /static/ {
        alias /var/www/website-cmm-django/smile/staticfiles/;
    }

    location /media/ {
        alias /var/www/website-cmm-django/smile/media/;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/var/www/website-cmm-django/smile/smile.sock;
    }
}
```

```bash
# Enable site
ln -s /etc/nginx/sites-available/cmm-universal.com /etc/nginx/sites-enabled/
nginx -t
systemctl restart nginx
```

**5. Setup SSL with Let's Encrypt:**
```bash
# Install Certbot
apt install certbot python3-certbot-nginx -y

# Get SSL Certificate
certbot --nginx -d cmm-universal.com -d www.cmm-universal.com

# Auto-renewal (จะทำให้อัตโนมัติ)
certbot renew --dry-run
```

**6. ตั้งค่า DNS:**
```
Type: A
Name: @
Value: <VPS-IP-Address>

Type: A
Name: www
Value: <VPS-IP-Address>
```

---

## 🌐 Domain Registrars - วิธีตั้งค่า DNS

### **Namecheap**
1. Login → Domain List → Manage
2. Advanced DNS → Add New Record
3. เพิ่ม A/CNAME records ตามข้างบน
4. Save Changes
5. รอ 5-30 นาที (DNS propagation)

### **GoDaddy**
1. Login → My Products → Domains
2. DNS → Manage Zones
3. เพิ่ม records
4. Save

### **Cloudflare** (แนะนำ - ฟรี CDN + SSL)
1. เพิ่ม site: cmm-universal.com
2. เปลี่ยน Nameservers ที่ Domain Registrar:
   ```
   NS1: bella.ns.cloudflare.com
   NS2: carter.ns.cloudflare.com
   ```
3. เพิ่ม DNS records ใน Cloudflare Dashboard
4. SSL/TLS → Full (strict)
5. Speed → Auto Minify (เปิดทั้งหมด)
6. Caching → Browser Cache TTL: 1 month

**ข้อดี Cloudflare:**
- ✅ CDN ฟรี (เร็วขึ้น)
- ✅ SSL ฟรี
- ✅ DDoS protection
- ✅ Cache static files
- ✅ Analytics

---

## 🧪 ทดสอบ DNS

### **1. ตรวจสอบว่า DNS propagate แล้ว:**
```bash
# Linux/Mac
nslookup cmm-universal.com
dig cmm-universal.com

# Windows
nslookup cmm-universal.com
```

### **2. ตรวจสอบออนไลน์:**
- https://www.whatsmydns.net
- https://dnschecker.org
- https://mxtoolbox.com/SuperTool.aspx

### **3. ตรวจสอบ SSL:**
- https://www.ssllabs.com/ssltest/

---

## ⏱️ DNS Propagation Time

| Provider | เวลาโดยประมาณ |
|----------|---------------|
| Cloudflare | 5-10 นาที |
| Namecheap | 15-30 นาที |
| GoDaddy | 30-60 นาที |
| Standard DNS | 24-48 ชั่วโมง |

**Tips:**
- ลด TTL เป็น 300 (5 นาที) ก่อนเปลี่ยน DNS
- หลังเปลี่ยนแล้ว 24 ชม. เพิ่ม TTL กลับเป็น 3600

---

## 🔧 Troubleshooting

### **ปัญหา: DNS ไม่ propagate**
```bash
# Clear DNS cache (Mac)
sudo dscacheutil -flushcache; sudo killall -HUP mDNSResponder

# Clear DNS cache (Windows)
ipconfig /flushdns

# Clear DNS cache (Linux)
sudo systemd-resolve --flush-caches
```

### **ปัญหา: SSL ไม่ทำงาน**
1. ตรวจสอบว่า DNS ชี้ถูกต้อง
2. รอ DNS propagate ให้เสร็จก่อน
3. ใช้ Certbot หรือ Cloudflare SSL

### **ปัญหา: www ไม่ทำงาน**
- เพิ่ม CNAME record สำหรับ www
- หรือเพิ่ม A record สำหรับ www ชี้ไปที่ IP เดียวกัน

---

## 📊 DNS Records Checklist

### ก่อน Go Live:
- [ ] A record สำหรับ @ (domain หลัก)
- [ ] A/CNAME record สำหรับ www
- [ ] TXT record สำหรับ Google verification
- [ ] SSL Certificate installed
- [ ] DNS propagation เสร็จสมบูรณ์
- [ ] ทดสอบ https://cmm-universal.com
- [ ] ทดสอบ https://www.cmm-universal.com
- [ ] ทดสอบ http → https redirect

### Optional:
- [ ] MX records (ถ้าใช้ email)
- [ ] SPF record (TXT)
- [ ] DKIM record (TXT)
- [ ] DMARC record (TXT)
- [ ] CAA record (ควบคุม SSL certificate)

---

## 🚀 คำแนะนำสำหรับ cmm-universal.com

### **แนะนำ Hosting Stack:**
```
Option 1 (ง่ายที่สุด):
└─ Vercel + Cloudflare DNS
   ├─ Deploy: Auto from GitHub
   ├─ SSL: Auto
   └─ CDN: Included

Option 2 (ดีที่สุดสำหรับ Django):
└─ Railway + Cloudflare DNS
   ├─ Django support: ดีเยี่ยม
   ├─ Database: PostgreSQL included
   └─ Price: ~$5/month

Option 3 (Full Control):
└─ VPS (DigitalOcean) + Cloudflare
   ├─ Full control
   ├─ Best performance
   └─ Price: ~$6/month
```

### **Step-by-Step สำหรับมือใหม่:**

1. **ซื้อ Domain:**
   - Namecheap.com (ราคาดี ~$10/year)
   - GoDaddy.com

2. **ตั้งค่า Cloudflare:**
   - สมัคร Cloudflare (ฟรี)
   - เพิ่ม cmm-universal.com
   - เปลี่ยน Nameservers

3. **Deploy to Railway:**
   - เชื่อม GitHub
   - Deploy
   - เพิ่ม custom domain

4. **ตั้งค่า DNS ใน Cloudflare:**
   ```
   Type: CNAME
   Name: @
   Value: <your-app>.up.railway.app
   Proxy: ON (ปุ่มสีส้ม)

   Type: CNAME
   Name: www
   Value: <your-app>.up.railway.app
   Proxy: ON
   ```

5. **รอ 5-10 นาที**
6. **เข้า https://cmm-universal.com** ✅

---

## 📞 Support

- **Cloudflare Support:** https://support.cloudflare.com
- **Railway Discord:** https://discord.gg/railway
- **DigitalOcean Docs:** https://docs.digitalocean.com

---

**Last Updated:** 2025-10-16
**Domain:** cmm-universal.com
**Status:** Ready for DNS configuration
