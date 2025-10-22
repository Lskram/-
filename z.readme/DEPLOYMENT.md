# 🚀 Production Deployment Checklist

> **📌 สำหรับการตั้งค่า DNS:** ดูรายละเอียดใน [DNS_SETUP.md](./DNS_SETUP.md)

## 📋 Pre-Deployment Checklist

### 1. Environment Setup
- [ ] Copy `.env.example` to `.env`
  ```bash
  cp smile/.env.example smile/.env
  ```

- [ ] Generate new SECRET_KEY
  ```bash
  python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
  ```

- [ ] Update `.env` file with production values:
  - [ ] `SECRET_KEY` (use generated key above)
  - [ ] `DEBUG=False`
  - [ ] `ALLOWED_HOSTS` (add your domain)
  - [ ] `YOUTUBE_API_KEY` (your actual API key)

### 2. Dependencies Installation
- [ ] Install production requirements
  ```bash
  pip install -r requirements.txt
  ```

### 3. Database Setup
- [ ] Run migrations
  ```bash
  python smile/manage.py migrate
  ```

- [ ] Create superuser
  ```bash
  python smile/manage.py createsuperuser
  ```

### 4. Static Files
- [ ] Create logs directory
  ```bash
  mkdir -p smile/logs
  ```

- [ ] Collect static files
  ```bash
  python smile/manage.py collectstatic --noinput
  ```

### 5. Security Checks
- [ ] Run Django security check
  ```bash
  python smile/manage.py check --deploy
  ```

- [ ] Verify `.env` is in `.gitignore`
- [ ] Ensure no sensitive data in Git history

---

## 🔒 Security Features Enabled

### Production Security Headers (when DEBUG=False):
- ✅ HTTPS redirect (`SECURE_SSL_REDIRECT`)
- ✅ HSTS enabled (1 year)
- ✅ Secure cookies (`SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`)
- ✅ XSS protection
- ✅ Content type sniffing prevention
- ✅ Clickjacking protection (X-Frame-Options: DENY)
- ✅ Referrer policy (same-origin)

### Static Files:
- ✅ WhiteNoise for efficient static file serving
- ✅ Compressed static files
- ✅ Manifest static files storage

---

## 🌐 Deployment Options

### Option 1: Heroku
```bash
# Install Heroku CLI and login
heroku login

# Create new app
heroku create your-app-name

# Set environment variables
heroku config:set SECRET_KEY='your-secret-key'
heroku config:set DEBUG=False
heroku config:set YOUTUBE_API_KEY='your-api-key'

# Create Procfile
echo "web: gunicorn smile.wsgi --chdir smile" > Procfile

# Deploy
git push heroku main
heroku run python smile/manage.py migrate
heroku run python smile/manage.py createsuperuser
```

### Option 2: Railway
1. Connect GitHub repository
2. Set environment variables in Railway dashboard
3. Railway will auto-detect Django and deploy

### Option 3: DigitalOcean App Platform
1. Connect GitHub repository
2. Configure environment variables
3. Set build command: `pip install -r requirements.txt`
4. Set run command: `gunicorn smile.wsgi --chdir smile`

### Option 4: VPS (Ubuntu/Debian)
```bash
# Install system dependencies
sudo apt update
sudo apt install python3-pip python3-venv nginx

# Setup project
cd /var/www/website-cmm-django
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Setup Gunicorn service
sudo nano /etc/systemd/system/smile.service

# Configure Nginx reverse proxy
sudo nano /etc/nginx/sites-available/smile

# Enable and start services
sudo systemctl enable smile
sudo systemctl start smile
sudo systemctl restart nginx
```

---

## 🧪 Testing Before Deploy

### Local Production Test:
```bash
# Set environment variables
export DEBUG=False
export SECRET_KEY='test-key'
export ALLOWED_HOSTS='localhost,127.0.0.1'

# Run with Gunicorn
cd smile
gunicorn smile.wsgi:application --bind 0.0.0.0:8000
```

### Check Security:
```bash
python smile/manage.py check --deploy
```

---

## 📊 Monitoring & Maintenance

### Health Checks:
- Monitor error logs: `tail -f smile/logs/django.log`
- Check server status: `systemctl status smile` (VPS)
- Monitor disk space for media/static files

### Regular Updates:
```bash
# Update dependencies
pip install -r requirements.txt --upgrade

# Run migrations
python smile/manage.py migrate

# Collect static files
python smile/manage.py collectstatic --noinput

# Restart server
sudo systemctl restart smile  # VPS
# or restart in your hosting platform
```

---

## 🆘 Troubleshooting

### Common Issues:

#### Static files not loading:
```bash
python smile/manage.py collectstatic --clear --noinput
```

#### Database connection errors:
- Verify database credentials in `.env`
- Check database server is running
- Run migrations: `python smile/manage.py migrate`

#### YouTube API not working:
- Verify API key in `.env`
- Check API quota in Google Cloud Console
- Ensure YouTube Data API v3 is enabled

#### 500 Internal Server Error:
- Check logs: `tail -f smile/logs/django.log`
- Verify `DEBUG=False` and `ALLOWED_HOSTS` is set
- Run: `python smile/manage.py check --deploy`

---

## 📞 Support

- Django Documentation: https://docs.djangoproject.com/
- WhiteNoise Documentation: http://whitenoise.evans.io/
- Gunicorn Documentation: https://docs.gunicorn.org/

---

## ✅ Final Checklist Before Going Live

- [ ] All environment variables configured
- [ ] DEBUG=False
- [ ] SECRET_KEY changed from default
- [ ] ALLOWED_HOSTS includes your domain
- [ ] Static files collected
- [ ] Database migrations applied
- [ ] Superuser created
- [ ] Security check passed
- [ ] SSL/TLS certificate configured
- [ ] Backups configured
- [ ] Monitoring setup
- [ ] Error logging configured

---

**Last Updated:** 2025-10-16
**Django Version:** 5.2.7
**Python Version:** 3.10+
