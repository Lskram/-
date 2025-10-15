# ☁️ AWS Free Tier Deployment Guide - CMM Universal

## 🎁 AWS Free Tier คืออะไร?

AWS Free Tier เป็นแพ็กเกจฟรีจาก Amazon Web Services ที่ให้ใช้บริการต่างๆ **ฟรี 12 เดือน** หลังสมัครใหม่

---

## ✅ บริการ AWS Free Tier ที่ใช้ได้กับ Django

### **1. EC2 (เสมือน VPS)**
```
✅ t2.micro หรือ t3.micro
✅ 750 ชั่วโมง/เดือน (เพียงพอสำหรับ 1 instance ตลอด 24/7)
✅ 1 vCPU, 1GB RAM
✅ Linux/Ubuntu
✅ 30GB EBS Storage
```

### **2. RDS (Database)**
```
✅ db.t2.micro หรือ db.t3.micro
✅ 750 ชั่วโมง/เดือน
✅ 20GB Storage
✅ PostgreSQL, MySQL, MariaDB
```

### **3. S3 (File Storage)**
```
✅ 5GB Storage
✅ 20,000 GET requests/เดือน
✅ 2,000 PUT requests/เดือน
✅ เหมาะสำหรับ static files, media files
```

### **4. CloudFront (CDN)**
```
✅ 50GB Data Transfer Out
✅ 2,000,000 HTTP/HTTPS Requests
```

### **5. Elastic Load Balancer**
```
✅ 750 ชั่วโมง/เดือน (ALB หรือ NLB)
✅ 15GB Data Processing
```

### **6. Route 53 (DNS)**
```
✅ 1 Hosted Zone (ฟรี 12 เดือนแรก)
✅ 1 ล้าน queries/เดือน
```

---

## 🚀 วิธี Deploy Django บน AWS Free Tier

### **Option 1: EC2 + RDS (แนะนำสำหรับมือใหม่)** ⭐⭐⭐⭐⭐

#### **Step 1: สร้าง EC2 Instance**

```bash
# 1. ไปที่ AWS Console → EC2 → Launch Instance

# 2. เลือก:
- Name: cmm-universal-web
- AMI: Ubuntu Server 22.04 LTS (Free tier eligible)
- Instance type: t2.micro (Free tier eligible)
- Key pair: สร้างใหม่และ download .pem file
- Network settings:
  ✅ Allow SSH (port 22)
  ✅ Allow HTTP (port 80)
  ✅ Allow HTTPS (port 443)
- Storage: 30GB gp3 (Free tier eligible)

# 3. Launch instance
```

#### **Step 2: Connect ผ่าน SSH**

```bash
# Mac/Linux
chmod 400 your-key.pem
ssh -i your-key.pem ubuntu@YOUR_EC2_PUBLIC_IP

# Windows (ใช้ PuTTY หรือ WSL)
ssh -i your-key.pem ubuntu@YOUR_EC2_PUBLIC_IP
```

#### **Step 3: ติดตั้ง Dependencies**

```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python 3.11
sudo apt install python3.11 python3.11-venv python3-pip -y

# Install Nginx
sudo apt install nginx -y

# Install Git
sudo apt install git -y

# Install PostgreSQL client (สำหรับเชื่อม RDS)
sudo apt install postgresql-client libpq-dev -y
```

#### **Step 4: Clone Project**

```bash
# สร้าง directory
sudo mkdir -p /var/www
sudo chown -R ubuntu:ubuntu /var/www
cd /var/www

# Clone repository
git clone https://github.com/yourusername/website-cmm-django.git
cd website-cmm-django

# สร้าง virtual environment
python3.11 -m venv .venv
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
pip install gunicorn psycopg2-binary
```

#### **Step 5: สร้าง RDS Database (PostgreSQL)**

```bash
# 1. ไปที่ AWS Console → RDS → Create database

# 2. เลือก:
- Engine: PostgreSQL 15
- Template: Free tier
- DB instance identifier: cmm-universal-db
- Master username: postgres
- Master password: <strong-password>
- DB instance class: db.t3.micro (Free tier)
- Storage: 20GB gp2
- VPC: Same VPC as EC2
- Public access: No
- VPC security group: สร้างใหม่
  ✅ Allow PostgreSQL (5432) from EC2 Security Group

# 3. Create database
```

#### **Step 6: ตั้งค่า Environment Variables**

```bash
# กลับไปที่ EC2
cd /var/www/website-cmm-django/smile

# สร้าง .env
cp .env.example .env
nano .env
```

**เนื้อหา .env:**
```bash
# Django
SECRET_KEY=<generate-new-secret-key>
DEBUG=False
ALLOWED_HOSTS=cmm-universal.com,www.cmm-universal.com,YOUR_EC2_PUBLIC_IP

# Database (RDS)
DATABASE_URL=postgresql://postgres:<password>@<rds-endpoint>:5432/postgres

# YouTube API
YOUTUBE_API_KEY=<your-api-key>

# AWS S3 (optional - สำหรับ static/media files)
USE_S3=False
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_STORAGE_BUCKET_NAME=
```

#### **Step 7: Generate SECRET_KEY**

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

#### **Step 8: ตั้งค่า Database**

```bash
# แก้ไข settings.py ให้รองรับ DATABASE_URL
# ติดตั้ง dj-database-url
pip install dj-database-url

# เพิ่มใน smile/smile/settings.py
```

**เพิ่มใน settings.py:**
```python
import dj_database_url

# Database
if os.getenv('DATABASE_URL'):
    DATABASES = {
        'default': dj_database_url.config(default=os.getenv('DATABASE_URL'))
    }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': BASE_DIR / 'db.sqlite3',
        }
    }
```

#### **Step 9: Run Migrations**

```bash
cd /var/www/website-cmm-django/smile
source /var/www/website-cmm-django/.venv/bin/activate

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic --noinput
```

#### **Step 10: Setup Gunicorn Service**

```bash
sudo nano /etc/systemd/system/cmm.service
```

**เนื้อหา:**
```ini
[Unit]
Description=CMM Universal Gunicorn daemon
After=network.target

[Service]
User=ubuntu
Group=www-data
WorkingDirectory=/var/www/website-cmm-django/smile
Environment="PATH=/var/www/website-cmm-django/.venv/bin"
ExecStart=/var/www/website-cmm-django/.venv/bin/gunicorn \
          --workers 2 \
          --bind unix:/var/www/website-cmm-django/smile/cmm.sock \
          smile.wsgi:application

[Install]
WantedBy=multi-user.target
```

```bash
# Start service
sudo systemctl daemon-reload
sudo systemctl enable cmm
sudo systemctl start cmm
sudo systemctl status cmm
```

#### **Step 11: Configure Nginx**

```bash
sudo nano /etc/nginx/sites-available/cmm
```

**เนื้อหา:**
```nginx
server {
    listen 80;
    server_name cmm-universal.com www.cmm-universal.com YOUR_EC2_PUBLIC_IP;

    location = /favicon.ico { access_log off; log_not_found off; }

    location /static/ {
        alias /var/www/website-cmm-django/smile/staticfiles/;
    }

    location /media/ {
        alias /var/www/website-cmm-django/smile/media/;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/var/www/website-cmm-django/smile/cmm.sock;
    }
}
```

```bash
# Enable site
sudo ln -s /etc/nginx/sites-available/cmm /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

#### **Step 12: ตั้งค่า DNS (Route 53)**

```bash
# 1. ไปที่ AWS Console → Route 53 → Hosted zones
# 2. Create hosted zone: cmm-universal.com
# 3. เพิ่ม A record:
Type: A
Name: @
Value: YOUR_EC2_PUBLIC_IP
TTL: 300

# 4. เพิ่ม CNAME record (www):
Type: CNAME
Name: www
Value: cmm-universal.com
TTL: 300

# 5. คัดลอก Nameservers ไปตั้งค่าที่ Domain Registrar
```

#### **Step 13: ติดตั้ง SSL (Let's Encrypt)**

```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx -y

# สร้าง SSL certificate
sudo certbot --nginx -d cmm-universal.com -d www.cmm-universal.com

# Auto-renewal test
sudo certbot renew --dry-run
```

#### **Step 14: ทดสอบ**

```bash
# เข้า browser
https://cmm-universal.com

# ตรวจสอบ logs
sudo journalctl -u cmm -f
sudo tail -f /var/log/nginx/error.log
```

---

### **Option 2: Elastic Beanstalk (แนะนำสำหรับผู้ที่ต้องการ Auto-scaling)** ⭐⭐⭐⭐

```bash
# 1. Install EB CLI
pip install awsebcli

# 2. Initialize
cd /path/to/website-cmm-django
eb init -p python-3.11 cmm-universal

# 3. Create environment
eb create cmm-production

# 4. Deploy
eb deploy

# 5. Open
eb open
```

**สร้าง .ebextensions/django.config:**
```yaml
option_settings:
  aws:elasticbeanstalk:container:python:
    WSGIPath: smile.smile.wsgi:application
  aws:elasticbeanstalk:application:environment:
    DJANGO_SETTINGS_MODULE: smile.settings
    PYTHONPATH: /var/app/current/smile:$PYTHONPATH
```

---

### **Option 3: ECS (Docker) + Fargate** ⭐⭐⭐

```bash
# 1. Build Docker image
docker build -t cmm-universal .

# 2. Push to ECR (Elastic Container Registry)
aws ecr create-repository --repository-name cmm-universal
aws ecr get-login-password --region ap-southeast-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.ap-southeast-1.amazonaws.com
docker tag cmm-universal:latest <account-id>.dkr.ecr.ap-southeast-1.amazonaws.com/cmm-universal:latest
docker push <account-id>.dkr.ecr.ap-southeast-1.amazonaws.com/cmm-universal:latest

# 3. Create ECS Cluster + Service ผ่าน AWS Console
```

---

## 💾 S3 สำหรับ Static/Media Files (Optional)

### **ติดตั้ง django-storages**

```bash
pip install django-storages boto3
```

### **แก้ไข settings.py**

```python
# S3 Configuration
USE_S3 = os.getenv('USE_S3', 'False') == 'True'

if USE_S3:
    # AWS Settings
    AWS_ACCESS_KEY_ID = os.getenv('AWS_ACCESS_KEY_ID')
    AWS_SECRET_ACCESS_KEY = os.getenv('AWS_SECRET_ACCESS_KEY')
    AWS_STORAGE_BUCKET_NAME = os.getenv('AWS_STORAGE_BUCKET_NAME')
    AWS_S3_REGION_NAME = 'ap-southeast-1'  # Singapore

    # Static files
    STATICFILES_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
    STATIC_URL = f'https://{AWS_STORAGE_BUCKET_NAME}.s3.amazonaws.com/static/'

    # Media files
    DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
    MEDIA_URL = f'https://{AWS_STORAGE_BUCKET_NAME}.s3.amazonaws.com/media/'
```

### **สร้าง S3 Bucket**

```bash
# 1. ไปที่ AWS Console → S3 → Create bucket
# 2. Bucket name: cmm-universal-static
# 3. Region: ap-southeast-1 (Singapore)
# 4. Block all public access: OFF
# 5. Bucket policy:
```

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "PublicReadGetObject",
            "Effect": "Allow",
            "Principal": "*",
            "Action": "s3:GetObject",
            "Resource": "arn:aws:s3:::cmm-universal-static/*"
        }
    ]
}
```

```bash
# 6. Upload static files
python manage.py collectstatic --noinput
```

---

## 📊 เปรียบเทียบ AWS Options

| Option | ความยาก | Auto-scaling | ราคา (หลัง Free Tier) | แนะนำสำหรับ |
|--------|---------|--------------|----------------------|------------|
| **EC2 + RDS** | ⭐⭐⭐ ปานกลาง | ❌ Manual | ~$20-30/เดือน | Full control |
| **Elastic Beanstalk** | ⭐⭐ ง่าย | ✅ Auto | ~$30-50/เดือน | Auto-scaling |
| **ECS Fargate** | ⭐⭐⭐⭐ ยาก | ✅ Auto | ~$40-60/เดือน | Enterprise |
| **Lightsail** | ⭐ ง่ายสุด | ❌ Manual | ~$5-10/เดือน | เริ่มต้น |

---

## 💰 ประมาณการค่าใช้จ่าย AWS

### **12 เดือนแรก (Free Tier):**
```
EC2 t2.micro: ฟรี (750 ชม/เดือน)
RDS db.t2.micro: ฟรี (750 ชม/เดือน)
S3: ฟรี (5GB)
CloudFront: ฟรี (50GB)
Route 53: ~$0.50/เดือน (Hosted zone)
────────────────────────
รวม: ~$0.50/เดือน
```

### **หลัง 12 เดือน:**
```
EC2 t2.micro: ~$10/เดือน
RDS db.t2.micro: ~$15/เดือน
S3: ~$0.50/เดือน (20GB)
CloudFront: ~$2/เดือน (100GB)
Route 53: ~$0.50/เดือน
Elastic IP: ฟรี (ถ้าใช้งาน)
Data Transfer: ~$2/เดือน (10GB)
────────────────────────
รวม: ~$30/เดือน
```

### **Tips ประหยัด:**
- ใช้ Reserved Instances (ลด ~40%)
- ใช้ Spot Instances (ลด ~70% แต่ไม่แนะนำสำหรับ production)
- Stop EC2 เมื่อไม่ใช้ (เสียเฉพาะ storage)
- ใช้ CloudFront สำหรับ cache static files
- ใช้ S3 Intelligent-Tiering

---

## 🔒 Security Best Practices

### **1. Security Group**
```bash
# EC2 Security Group:
- SSH (22): จำกัด IP ของคุณเท่านั้น
- HTTP (80): 0.0.0.0/0
- HTTPS (443): 0.0.0.0/0

# RDS Security Group:
- PostgreSQL (5432): จาก EC2 Security Group เท่านั้น
```

### **2. IAM Roles**
```bash
# สร้าง IAM Role สำหรับ EC2
- AmazonS3FullAccess (ถ้าใช้ S3)
- CloudWatchLogsFullAccess (สำหรับ logs)
```

### **3. Backup**
```bash
# RDS Automated Backups (ฟรี 7 วัน)
- เปิด Automated backups
- Retention period: 7 days
- Backup window: 03:00-04:00 UTC

# EC2 Snapshots (AMI)
aws ec2 create-image --instance-id i-xxxxx --name "cmm-backup-$(date +%Y%m%d)"
```

### **4. Monitoring**
```bash
# CloudWatch (ฟรีใน Free Tier)
- CPU Utilization
- Network In/Out
- Disk I/O
- RDS Connections

# Set Alarms:
aws cloudwatch put-metric-alarm \
  --alarm-name cpu-high \
  --alarm-description "CPU > 80%" \
  --metric-name CPUUtilization \
  --threshold 80
```

---

## 🚨 Troubleshooting

### **ปัญหา: EC2 ไม่ถึง**
```bash
# ตรวจสอบ Security Group
- Allow port 22, 80, 443
- Source: 0.0.0.0/0 หรือ IP ของคุณ

# ตรวจสอบ Elastic IP
- ต้อง associate กับ EC2 instance
```

### **ปัญหา: RDS connection refused**
```bash
# ตรวจสอบ Security Group
- Allow port 5432 from EC2 Security Group

# ตรวจสอบ VPC
- EC2 และ RDS ต้องอยู่ใน VPC เดียวกัน

# ทดสอบจาก EC2
psql -h <rds-endpoint> -U postgres -d postgres
```

### **ปัญหา: Static files ไม่โหลด**
```bash
# ตรวจสอบ collectstatic
python manage.py collectstatic --noinput

# ตรวจสอบ Nginx
sudo nginx -t
sudo systemctl restart nginx

# ตรวจสอบ permissions
sudo chown -R ubuntu:www-data /var/www/website-cmm-django/smile/staticfiles
sudo chmod -R 755 /var/www/website-cmm-django/smile/staticfiles
```

---

## ✅ Checklist - AWS Free Tier Deployment

### ก่อน Deploy:
- [ ] สมัคร AWS Account (ต้องมี Credit Card)
- [ ] ตรวจสอบว่ายังอยู่ใน Free Tier (12 เดือนแรก)
- [ ] เตรียม Domain (cmm-universal.com)
- [ ] Generate SECRET_KEY
- [ ] เตรียม YOUTUBE_API_KEY

### EC2 Setup:
- [ ] สร้าง EC2 Instance (t2.micro)
- [ ] เปิด Security Group (22, 80, 443)
- [ ] Connect ผ่าน SSH
- [ ] ติดตั้ง dependencies
- [ ] Clone project

### RDS Setup:
- [ ] สร้าง RDS PostgreSQL (db.t2.micro)
- [ ] ตั้งค่า Security Group (5432 from EC2)
- [ ] สร้าง database และ user
- [ ] Test connection จาก EC2

### Application Setup:
- [ ] Setup .env file
- [ ] Run migrations
- [ ] Create superuser
- [ ] Collect static files
- [ ] Setup Gunicorn service
- [ ] Configure Nginx

### DNS & SSL:
- [ ] ตั้งค่า Route 53 Hosted Zone
- [ ] เพิ่ม A record
- [ ] ติดตั้ง SSL (Let's Encrypt)
- [ ] Test HTTPS

### Testing:
- [ ] ทดสอบ http → https redirect
- [ ] ทดสอบ static files
- [ ] ทดสอบ media files
- [ ] ทดสอบ YouTube integration
- [ ] ทดสอบ Admin panel

---

## 📞 Support & Resources

- **AWS Documentation:** https://docs.aws.amazon.com
- **AWS Free Tier:** https://aws.amazon.com/free
- **AWS Pricing Calculator:** https://calculator.aws
- **Django on AWS:** https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create-deploy-python-django.html

---

## 🎯 สรุป: ควรใช้ AWS Free Tier ไหม?

### ✅ **ควรใช้ถ้า:**
- ต้องการทดลอง AWS ฟรี 12 เดือน
- ต้องการ full control (EC2)
- มีประสบการณ์ Linux/VPS
- ต้องการ PostgreSQL database ฟรี
- ต้องการ scalability ในอนาคต

### ❌ **ไม่ควรใช้ถ้า:**
- ไม่มี Credit Card
- ไม่มีประสบการณ์ Linux
- ต้องการความง่าย (เลือก Railway/Render ดีกว่า)
- กลัว Auto-billing หลังหมด Free Tier

---

## 🚀 คำแนะนำสุดท้าย

**สำหรับมือใหม่:**
```
แนะนำ: Railway หรือ Render
→ Deploy ง่ายกว่า, ไม่ต้องจัดการ server
→ Free tier เพียงพอสำหรับเริ่มต้น
```

**สำหรับที่มีประสบการณ์:**
```
แนะนำ: AWS EC2 + RDS (Free Tier)
→ ฟรี 12 เดือนแรก
→ Full control
→ Scalable
→ Professional setup
```

**สำหรับ Production จริงจัง:**
```
แนะนำ: AWS Elastic Beanstalk หรือ ECS
→ Auto-scaling
→ Load balancing
→ High availability
→ Managed service
```

---

**Last Updated:** 2025-10-16
**Domain:** cmm-universal.com
**Free Tier Duration:** 12 เดือนแรก
**Recommended for:** มีประสบการณ์ Linux/VPS, ต้องการ full control
