# Crystal Music & Media (CMM) - Official Website

[![Django](https://img.shields.io/badge/Django-5.2.7-green.svg)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-blue.svg)](https://www.postgresql.org/)
[![License](https://img.shields.io/badge/License-Proprietary-red.svg)]()

เว็บไซต์ทางการของ Crystal Music & Media (CMM) - ค่ายเพลงไทยสายแดนซ์ พร้อมทีมไลฟ์สดมืออาชีพและบริการ MCN

🌐 **Website:** [https://cmm-universal.com](https://cmm-universal.com)

---

## 📋 Table of Contents

- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Quick Start](#-quick-start)
- [Project Structure](#-project-structure)
- [Development](#-development)
- [Deployment](#-deployment)
- [Documentation](#-documentation)
- [License](#-license)

---

## ✨ Features

### 🎵 ค่ายเพลง (Music Label)
- ศิลปิน: GIFTcyou, Thailand Dan Smile, ShiOzzy
- Music Video Gallery พร้อม YouTube Integration
- Real-time YouTube Comments ด้วย YouTube Data API v3
- Responsive Design สำหรับทุกขนาดหน้าจอ

### 📱 Mobile-First UX
- Bottom Sheet UI สำหรับ Comments บน Mobile
- Touch-optimized Interface
- Swipe Gestures Support
- Progressive Web App (PWA) Ready

### 🔍 SEO Optimized
- Google Analytics 4 Integration
- Google Search Console Verification
- Facebook Domain Verification
- Open Graph & Twitter Card Meta Tags
- JSON-LD Structured Data (Organization, Artists, Services)

### 🚀 Performance
- Whitenoise Static Files with Compression
- Nginx Reverse Proxy with Gzip
- Static & Media Files Caching (30 days)
- Docker Multi-stage Builds
- Production-ready Configuration

---

## 🛠 Tech Stack

### Backend
- **Django 5.2.7** - Python Web Framework
- **PostgreSQL 15** - Database
- **Gunicorn** - WSGI HTTP Server
- **Whitenoise** - Static Files Serving

### Frontend
- **HTML5/CSS3/JavaScript** - Vanilla JS (No Framework)
- **Responsive Design** - Mobile-First Approach
- **Glassmorphism UI** - Modern Design Style

### DevOps
- **Docker & Docker Compose** - Containerization
- **Nginx** - Web Server & Reverse Proxy
- **DigitalOcean** - Cloud Hosting
- **Cloudflare** - CDN & DNS

### APIs & Integrations
- **YouTube Data API v3** - Comments & Video Data
- **Google Analytics 4** - Analytics
- **Facebook Pixel** - Marketing (Ready)

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- PostgreSQL 15+
- Docker & Docker Compose (for production)

### Local Development

```bash
# Clone repository
git clone https://github.com/your-org/website-cmm-django.git
cd website-cmm-django

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp smile/.env.example smile/.env

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic --noinput

# Run development server
python manage.py runserver
```

Visit: http://localhost:8000

### Docker Development

```bash
# Build and run
docker-compose up -d --build

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

---

## 📁 Project Structure

```
website-cmm-django/
├── smile/                      # Main Django Project
│   ├── smile/                  # Project Settings
│   │   ├── settings.py        # Django Settings
│   │   ├── urls.py            # URL Configuration
│   │   └── seo.py             # SEO Configuration
│   ├── pages/                 # Main App
│   │   ├── templates/         # HTML Templates
│   │   │   ├── black.html    # Homepage
│   │   │   ├── middle.html   # Main Content
│   │   │   └── right_Box.html # Video List
│   │   ├── views.py           # Views
│   │   └── urls.py            # App URLs
│   ├── static/                # Static Files
│   └── media/                 # Media Files
├── nginx/                     # Nginx Configuration
├── scripts/                   # Deployment Scripts
├── z.readme/                  # Documentation
├── docker-compose.yml         # Development Docker
├── docker-compose.prod.yml    # Production Docker
├── Dockerfile                 # Docker Image
└── requirements.txt           # Python Dependencies
```

---

## 💻 Development

### Environment Variables

Create `smile/.env` file:

```env
# Django
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DATABASE_URL=postgresql://user:password@localhost:5432/cmm_db

# YouTube API
YOUTUBE_API_KEY=your-youtube-api-key

# SEO (Optional)
GOOGLE_ANALYTICS_ID=G-XXXXXXXXXX
GOOGLE_SITE_VERIFICATION=your-verification-code
FACEBOOK_DOMAIN_VERIFICATION=your-verification-code
FACEBOOK_APP_ID=your-app-id
```

### Database Migrations

```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Rollback migration
python manage.py migrate pages 0001
```

### Static Files

```bash
# Collect static files
python manage.py collectstatic --noinput

# Clear static files
python manage.py collectstatic --clear --noinput
```

---

## 🚀 Deployment

### Production Deployment (DigitalOcean)

```bash
# SSH to server
ssh root@147.50.228.51

# Pull latest code
cd /root/app/website-cmm-django
git pull origin dev-website-v.1

# Build and restart
docker compose -f docker-compose.prod.yml up -d --build

# Check logs
docker logs cmm_web -f
```

### Detailed Guides

See [z.readme/DEPLOYMENT.md](z.readme/DEPLOYMENT.md) for detailed deployment instructions.

---

## 📚 Documentation

### Available Documentation

| Document | Description |
|----------|-------------|
| [DEPLOYMENT.md](z.readme/DEPLOYMENT.md) | Production deployment guide |
| [SEO_GUIDE.md](z.readme/SEO_GUIDE.md) | SEO setup and optimization |
| [YOUTUBE_API_SETUP.md](z.readme/YOUTUBE_API_SETUP.md) | YouTube API integration |
| [MOBILE_BOTTOM_SHEET_RESTORE.md](z.readme/MOBILE_BOTTOM_SHEET_RESTORE.md) | Mobile UI restore guide |
| [SERVER_OPTIMIZATION_REPORT.md](z.readme/SERVER_OPTIMIZATION_REPORT.md) | Performance optimization |

### Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Docker Documentation](https://docs.docker.com/)
- [Nginx Documentation](https://nginx.org/en/docs/)

---

## 🔐 Security

- HTTPS/SSL via Cloudflare
- Security Headers (HSTS, X-Frame-Options, CSP)
- Environment Variables for Secrets
- Regular Security Updates
- Restricted SSH Access

---

## 📊 Performance

Current Status (as of 2025-10-16):

- **Page Load Time:** < 1 second
- **Static Files:** Cached 30 days
- **Gzip Compression:** Enabled
- **HTTP/2:** Enabled
- **Disk Usage:** 15 GB / 40 GB (40%)
- **Memory Usage:** 1.4 GB / 3.8 GB (37%)
- **Uptime:** 99.9%

---

## 🤝 Contributing

This is a private project for Crystal Music & Media. For internal contributions:

1. Create feature branch from `dev-website-v.1`
2. Make changes
3. Test locally
4. Submit pull request
5. Wait for review

---

## 📝 License

Proprietary - Copyright © 2025 Crystal Music & Media

All rights reserved. This code is proprietary and confidential.

---

## 📞 Contact

- **Website:** [https://cmm-universal.com](https://cmm-universal.com)
- **Facebook:** [@CMMOfficial](https://www.facebook.com/CMMOfficial)
- **Instagram:** [@cmmofficial](https://www.instagram.com/cmmofficial)
- **YouTube:** [@CrystalMusicMedia](https://www.youtube.com/@CrystalMusicMedia)

---

## 🎯 Roadmap

### ✅ Completed
- [x] YouTube Comments Integration
- [x] Mobile Bottom Sheet UI
- [x] SEO Optimization
- [x] Production Deployment
- [x] Server Optimization

### 🔄 In Progress
- [ ] Artist Pages
- [ ] Event Calendar
- [ ] Contact Form

### 📋 Planned
- [ ] Admin Dashboard Redesign
- [ ] Multi-language Support (EN/TH)
- [ ] PWA Features
- [ ] Live Streaming Integration
- [ ] E-commerce for Merchandise

---

**Built with ❤️ by Crystal Music & Media Team**

*Last Updated: 2025-10-16*
