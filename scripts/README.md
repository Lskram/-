# 🚀 Deployment Scripts

Scripts สำหรับ deploy CMM Universal ไปยัง AWS EC2

---

## 📋 Files

```
scripts/
├── setup-aws-ec2.sh      # Initial setup บน EC2 instance (ครั้งแรก)
├── deploy-aws-ec2.sh     # Deploy updates (ทุกครั้งที่มี code ใหม่)
└── README.md            # คู่มือนี้
```

---

## 🎯 Quick Start

### **ขั้นตอนที่ 1: Initial Setup (ครั้งแรกเท่านั้น)**

```bash
# 1. Upload script ไป EC2
scp -i your-key.pem scripts/setup-aws-ec2.sh ubuntu@YOUR_EC2_IP:~

# 2. SSH เข้า EC2
ssh -i your-key.pem ubuntu@YOUR_EC2_IP

# 3. Run setup script
bash setup-aws-ec2.sh
```

Script จะถาม:
- GitHub repository URL
- Domain name
- RDS database endpoint (optional)
- Django SECRET_KEY (auto-generate ถ้าไม่ใส่)

**ระยะเวลา:** ~10-15 นาที

---

### **ขั้นตอนที่ 2: Deploy Updates (ทุกครั้งที่มี code ใหม่)**

```bash
# 1. สร้าง deployment config
cp .env.deploy.example .env.deploy

# 2. แก้ไข config
nano .env.deploy

# 3. Run deployment
bash scripts/deploy-aws-ec2.sh
```

**ระยะเวลา:** ~1-2 นาที

---

## 📝 Detailed Guide

### **1. setup-aws-ec2.sh** - Initial Setup Script

**Purpose:** ตั้งค่า EC2 instance ครั้งแรก

**What it does:**
1. ✅ Update system packages
2. ✅ Install Python 3.11, Nginx, PostgreSQL client
3. ✅ Clone Git repository
4. ✅ Create virtual environment
5. ✅ Install Python dependencies (Django, Gunicorn, etc.)
6. ✅ Create .env configuration file
7. ✅ Run database migrations
8. ✅ Collect static files
9. ✅ Create superuser
10. ✅ Setup Gunicorn systemd service
11. ✅ Configure Nginx
12. ✅ Setup firewall (UFW)

**Usage:**

```bash
# Upload to EC2
scp -i your-key.pem scripts/setup-aws-ec2.sh ubuntu@YOUR_EC2_IP:~

# SSH to EC2
ssh -i your-key.pem ubuntu@YOUR_EC2_IP

# Run (will prompt for inputs)
bash setup-aws-ec2.sh
```

**Inputs Required:**
```
GitHub repository URL: https://github.com/yourusername/website-cmm-django.git
Domain name: cmm-universal.com
RDS endpoint: your-db.xxxxx.ap-southeast-1.rds.amazonaws.com
RDS password: your-database-password
SECRET_KEY: [press Enter to auto-generate]
```

**After Setup:**
```bash
# Update YouTube API key
nano /var/www/website-cmm-django/smile/.env

# Install SSL (after DNS propagation)
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d cmm-universal.com -d www.cmm-universal.com

# Test website
curl http://YOUR_EC2_IP
```

---

### **2. deploy-aws-ec2.sh** - Deployment Script

**Purpose:** Deploy code updates โดยอัตโนมัติ

**What it does:**
1. ✅ Pull latest code from Git
2. ✅ Install/update dependencies
3. ✅ Run database migrations
4. ✅ Collect static files
5. ✅ Run Django checks
6. ✅ Restart Gunicorn service
7. ✅ Verify service status

**Setup:**

```bash
# 1. Copy configuration template
cp .env.deploy.example .env.deploy

# 2. Edit configuration
nano .env.deploy
```

**Configuration (.env.deploy):**
```bash
EC2_HOST=54.123.456.789          # Your EC2 public IP or domain
EC2_USER=ubuntu                  # SSH user (usually ubuntu)
EC2_KEY_PATH=/path/to/key.pem   # Path to your SSH key
DEPLOY_PATH=/var/www/website-cmm-django  # Project path on EC2
GIT_BRANCH=main                  # Git branch to deploy
```

**Usage:**

```bash
# Deploy from your local machine
bash scripts/deploy-aws-ec2.sh
```

**Output Example:**
```
================================
AWS EC2 Deployment - CMM Universal
================================

Connecting to EC2 instance...
Host: 54.123.456.789
User: ubuntu

[1/7] Pulling latest code from Git...
[2/7] Installing dependencies...
[3/7] Running database migrations...
[4/7] Collecting static files...
[5/7] Running Django checks...
[6/7] Restarting Gunicorn...
[7/7] Checking service status...

✓ Deployment successful!

Website should be available at:
  http://54.123.456.789
  https://cmm-universal.com
```

---

## 🔧 Configuration Files

### **.env.deploy** (Local - for deployment script)
```bash
EC2_HOST=your-ec2-ip
EC2_USER=ubuntu
EC2_KEY_PATH=/path/to/key.pem
DEPLOY_PATH=/var/www/website-cmm-django
```

### **/var/www/website-cmm-django/smile/.env** (EC2 - for Django)
```bash
SECRET_KEY=django-insecure-xxx
DEBUG=False
ALLOWED_HOSTS=cmm-universal.com,www.cmm-universal.com,54.123.456.789
DATABASE_URL=postgresql://postgres:password@rds-endpoint:5432/postgres
YOUTUBE_API_KEY=your-youtube-api-key
```

---

## 🐛 Troubleshooting

### **Deployment Failed**

```bash
# 1. Check Gunicorn service status
ssh -i key.pem ubuntu@EC2_IP
sudo systemctl status cmm

# 2. View Gunicorn logs
sudo journalctl -u cmm -n 50 --no-pager

# 3. View Nginx logs
sudo tail -f /var/log/nginx/error.log

# 4. Restart services
sudo systemctl restart cmm
sudo systemctl restart nginx
```

### **Static Files Not Loading**

```bash
# SSH to EC2
ssh -i key.pem ubuntu@EC2_IP

# Collect static files manually
cd /var/www/website-cmm-django/smile
source ../.venv/bin/activate
python manage.py collectstatic --noinput

# Check permissions
sudo chown -R ubuntu:www-data /var/www/website-cmm-django/smile/staticfiles
sudo chmod -R 755 /var/www/website-cmm-django/smile/staticfiles

# Restart Nginx
sudo systemctl restart nginx
```

### **Database Connection Error**

```bash
# Test database connection from EC2
psql -h your-db.xxxxx.rds.amazonaws.com -U postgres -d postgres

# Check RDS Security Group
# Must allow connections from EC2 Security Group on port 5432

# Check .env file
cat /var/www/website-cmm-django/smile/.env
```

### **Permission Denied Errors**

```bash
# Fix ownership
sudo chown -R ubuntu:ubuntu /var/www/website-cmm-django

# Fix Gunicorn socket permissions
sudo chown ubuntu:www-data /var/www/website-cmm-django/smile/cmm.sock
```

---

## 📊 Common Commands

### **View Logs**
```bash
# Gunicorn logs
sudo journalctl -u cmm -f

# Nginx access logs
sudo tail -f /var/log/nginx/access.log

# Nginx error logs
sudo tail -f /var/log/nginx/error.log

# Django logs (if configured)
tail -f /var/www/website-cmm-django/smile/logs/django.log
```

### **Service Management**
```bash
# Restart services
sudo systemctl restart cmm
sudo systemctl restart nginx

# Check status
sudo systemctl status cmm
sudo systemctl status nginx

# Enable/disable services
sudo systemctl enable cmm
sudo systemctl disable cmm
```

### **Django Commands**
```bash
# SSH to EC2
ssh -i key.pem ubuntu@EC2_IP

cd /var/www/website-cmm-django/smile
source ../.venv/bin/activate

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic --noinput

# Django shell
python manage.py shell

# Security check
python manage.py check --deploy
```

---

## 🔐 Security Best Practices

### **SSH Key**
```bash
# Set correct permissions
chmod 400 your-key.pem

# Never commit key to Git
echo "*.pem" >> .gitignore
```

### **Environment Variables**
```bash
# Never commit .env or .env.deploy
echo ".env" >> .gitignore
echo ".env.deploy" >> .gitignore

# Use strong SECRET_KEY
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### **Firewall**
```bash
# Check firewall status
sudo ufw status

# Only allow necessary ports
sudo ufw allow 22/tcp   # SSH
sudo ufw allow 80/tcp   # HTTP
sudo ufw allow 443/tcp  # HTTPS
```

---

## 🚀 Advanced Usage

### **Deploy Specific Branch**
```bash
# Edit .env.deploy
GIT_BRANCH=develop

# Deploy
bash scripts/deploy-aws-ec2.sh
```

### **Automated Deployments with GitHub Actions**

Create `.github/workflows/deploy.yml`:

```yaml
name: Deploy to AWS EC2

on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest

    steps:
    - uses: actions/checkout@v2

    - name: Deploy to EC2
      env:
        EC2_HOST: ${{ secrets.EC2_HOST }}
        EC2_USER: ${{ secrets.EC2_USER }}
        EC2_KEY: ${{ secrets.EC2_KEY }}
      run: |
        echo "$EC2_KEY" > key.pem
        chmod 400 key.pem
        echo "EC2_HOST=$EC2_HOST" > .env.deploy
        echo "EC2_USER=$EC2_USER" >> .env.deploy
        echo "EC2_KEY_PATH=./key.pem" >> .env.deploy
        echo "DEPLOY_PATH=/var/www/website-cmm-django" >> .env.deploy
        bash scripts/deploy-aws-ec2.sh
```

### **Rollback to Previous Version**

```bash
# SSH to EC2
ssh -i key.pem ubuntu@EC2_IP

cd /var/www/website-cmm-django

# View commit history
git log --oneline -10

# Rollback to specific commit
git checkout abc1234

# Restart service
sudo systemctl restart cmm
```

---

## 📞 Support

**Documentation:**
- Main deployment guide: `z.readme/DEPLOYMENT.md`
- AWS Free Tier guide: `z.readme/AWS_FREE_TIER_GUIDE.md`
- Hosting comparison: `z.readme/HOSTING_COMPARISON.md`

**Common Issues:**
- Check logs: `sudo journalctl -u cmm -f`
- Test Django: `python manage.py check --deploy`
- Test Nginx: `sudo nginx -t`

**Resources:**
- Django Deployment: https://docs.djangoproject.com/en/5.0/howto/deployment/
- Gunicorn Docs: https://docs.gunicorn.org/
- Nginx Docs: https://nginx.org/en/docs/

---

**Last Updated:** 2025-10-16
**Website:** cmm-universal.com
**Target Platform:** AWS EC2 (Ubuntu 22.04)
