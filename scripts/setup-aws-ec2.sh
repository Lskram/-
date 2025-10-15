#!/bin/bash

# ============================================
# AWS EC2 Initial Setup Script - CMM Universal
# ============================================
#
# Usage:
#   1. Upload this script to EC2: scp -i key.pem setup-aws-ec2.sh ubuntu@EC2_IP:~
#   2. SSH to EC2: ssh -i key.pem ubuntu@EC2_IP
#   3. Run: bash setup-aws-ec2.sh
#
# This script will:
# - Update system packages
# - Install Python 3.11, Nginx, PostgreSQL client
# - Clone the repository
# - Setup virtual environment
# - Configure environment variables
# - Setup Gunicorn systemd service
# - Configure Nginx
# - Setup SSL with Let's Encrypt

set -e  # Exit on error

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${GREEN}================================================${NC}"
echo -e "${GREEN}AWS EC2 Initial Setup - CMM Universal${NC}"
echo -e "${GREEN}================================================${NC}"
echo ""

# Check if running as ubuntu user
if [ "$USER" != "ubuntu" ]; then
    echo -e "${RED}Please run this script as ubuntu user${NC}"
    exit 1
fi

# Get user inputs
echo -e "${YELLOW}Please provide the following information:${NC}"
echo ""

read -p "GitHub repository URL: " REPO_URL
read -p "Domain name (e.g., cmm-universal.com): " DOMAIN
read -p "RDS Database endpoint (or press Enter to skip): " DB_HOST
read -p "RDS Database password (or press Enter to skip): " DB_PASSWORD
read -sp "Django SECRET_KEY (or press Enter to generate): " SECRET_KEY
echo ""

# Generate SECRET_KEY if not provided
if [ -z "$SECRET_KEY" ]; then
    echo -e "${YELLOW}Generating SECRET_KEY...${NC}"
    SECRET_KEY=$(python3 -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")
fi

echo ""
echo -e "${GREEN}[1/10] Updating system packages...${NC}"
sudo apt update
sudo apt upgrade -y

echo ""
echo -e "${GREEN}[2/10] Installing dependencies...${NC}"
sudo apt install -y python3.11 python3.11-venv python3-pip nginx git postgresql-client libpq-dev

echo ""
echo -e "${GREEN}[3/10] Creating project directory...${NC}"
sudo mkdir -p /var/www
sudo chown -R ubuntu:ubuntu /var/www

echo ""
echo -e "${GREEN}[4/10] Cloning repository...${NC}"
cd /var/www
if [ ! -d "website-cmm-django" ]; then
    git clone "$REPO_URL" website-cmm-django
else
    echo "Repository already exists, pulling latest changes..."
    cd website-cmm-django
    git pull
fi

cd /var/www/website-cmm-django

echo ""
echo -e "${GREEN}[5/10] Setting up virtual environment...${NC}"
python3.11 -m venv .venv
source .venv/bin/activate

echo ""
echo -e "${GREEN}[6/10] Installing Python dependencies...${NC}"
pip install --upgrade pip
pip install -r requirements.txt
pip install gunicorn psycopg2-binary dj-database-url

echo ""
echo -e "${GREEN}[7/10] Creating .env file...${NC}"
cd smile

cat > .env <<EOF
# Django Settings
SECRET_KEY=$SECRET_KEY
DEBUG=False
ALLOWED_HOSTS=$DOMAIN,www.$DOMAIN,$(curl -s http://169.254.169.254/latest/meta-data/public-ipv4)

# Database
$(if [ -n "$DB_HOST" ]; then
    echo "DATABASE_URL=postgresql://postgres:${DB_PASSWORD}@${DB_HOST}:5432/postgres"
else
    echo "# DATABASE_URL=sqlite:///db.sqlite3  # Using SQLite for now"
fi)

# YouTube API
YOUTUBE_API_KEY=YOUR_YOUTUBE_API_KEY_HERE

# Security
CSRF_COOKIE_SECURE=True
SESSION_COOKIE_SECURE=True

# Optional: AWS S3
USE_S3=False
# AWS_ACCESS_KEY_ID=
# AWS_SECRET_ACCESS_KEY=
# AWS_STORAGE_BUCKET_NAME=
EOF

echo -e "${YELLOW}⚠️  Remember to update YOUTUBE_API_KEY in .env file!${NC}"

echo ""
echo -e "${GREEN}[8/10] Running Django setup...${NC}"

# Add dj-database-url support to settings.py if not already there
if ! grep -q "dj_database_url" smile/settings.py; then
    echo -e "${YELLOW}Adding database URL support to settings.py...${NC}"
    # This is a simplified approach - user may need to manually configure
    cat >> smile/settings.py <<'SETTINGS_EOF'

# Database URL Support
import dj_database_url
if os.getenv('DATABASE_URL'):
    DATABASES = {
        'default': dj_database_url.config(default=os.getenv('DATABASE_URL'))
    }
SETTINGS_EOF
fi

python manage.py migrate --noinput
python manage.py collectstatic --noinput

# Create superuser
echo ""
echo -e "${YELLOW}Create Django superuser:${NC}"
python manage.py createsuperuser

echo ""
echo -e "${GREEN}[9/10] Setting up Gunicorn systemd service...${NC}"
sudo tee /etc/systemd/system/cmm.service > /dev/null <<EOF
[Unit]
Description=CMM Universal Gunicorn daemon
After=network.target

[Service]
User=ubuntu
Group=www-data
WorkingDirectory=/var/www/website-cmm-django/smile
Environment="PATH=/var/www/website-cmm-django/.venv/bin"
ExecStart=/var/www/website-cmm-django/.venv/bin/gunicorn \\
          --workers 2 \\
          --bind unix:/var/www/website-cmm-django/smile/cmm.sock \\
          smile.wsgi:application

[Install]
WantedBy=multi-user.target
EOF

# Enable and start service
sudo systemctl daemon-reload
sudo systemctl enable cmm
sudo systemctl start cmm

# Check status
if sudo systemctl is-active --quiet cmm; then
    echo -e "${GREEN}✓ Gunicorn service started successfully${NC}"
else
    echo -e "${RED}✗ Gunicorn service failed to start${NC}"
    sudo journalctl -u cmm -n 20 --no-pager
fi

echo ""
echo -e "${GREEN}[10/10] Configuring Nginx...${NC}"

# Create Nginx configuration
sudo tee /etc/nginx/sites-available/cmm > /dev/null <<EOF
server {
    listen 80;
    server_name $DOMAIN www.$DOMAIN $(curl -s http://169.254.169.254/latest/meta-data/public-ipv4);

    location = /favicon.ico { access_log off; log_not_found off; }

    location /static/ {
        alias /var/www/website-cmm-django/smile/staticfiles/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }

    location /media/ {
        alias /var/www/website-cmm-django/smile/media/;
        expires 30d;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/var/www/website-cmm-django/smile/cmm.sock;
        proxy_set_header X-Forwarded-Proto \$scheme;
    }
}
EOF

# Enable site
sudo ln -sf /etc/nginx/sites-available/cmm /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default

# Test Nginx configuration
if sudo nginx -t; then
    sudo systemctl restart nginx
    echo -e "${GREEN}✓ Nginx configured successfully${NC}"
else
    echo -e "${RED}✗ Nginx configuration error${NC}"
    exit 1
fi

# Setup firewall
echo ""
echo -e "${GREEN}Setting up firewall...${NC}"
sudo ufw allow 22/tcp
sudo ufw allow 80/tcp
sudo ufw allow 443/tcp
echo "y" | sudo ufw enable

echo ""
echo -e "${GREEN}================================================${NC}"
echo -e "${GREEN}✓ Initial setup completed!${NC}"
echo -e "${GREEN}================================================${NC}"
echo ""
echo -e "${YELLOW}Next steps:${NC}"
echo ""
echo "1. Update .env file with your YouTube API key:"
echo "   nano /var/www/website-cmm-django/smile/.env"
echo ""
echo "2. Point your domain DNS to this server:"
echo "   A record: $DOMAIN → $(curl -s http://169.254.169.254/latest/meta-data/public-ipv4)"
echo "   A record: www.$DOMAIN → $(curl -s http://169.254.169.254/latest/meta-data/public-ipv4)"
echo ""
echo "3. Install SSL certificate (after DNS propagation):"
echo "   sudo apt install certbot python3-certbot-nginx -y"
echo "   sudo certbot --nginx -d $DOMAIN -d www.$DOMAIN"
echo ""
echo "4. Test your website:"
echo "   http://$(curl -s http://169.254.169.254/latest/meta-data/public-ipv4)"
echo "   http://$DOMAIN"
echo ""
echo "5. View logs:"
echo "   sudo journalctl -u cmm -f"
echo "   sudo tail -f /var/log/nginx/error.log"
echo ""
echo -e "${BLUE}For deployment updates, use: ./scripts/deploy-aws-ec2.sh${NC}"
