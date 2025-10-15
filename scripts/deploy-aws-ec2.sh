#!/bin/bash

# ============================================
# AWS EC2 Deployment Script - CMM Universal
# ============================================
#
# Usage: ./scripts/deploy-aws-ec2.sh
#
# Prerequisites:
# - SSH access to EC2 instance
# - SSH key file (.pem)
# - EC2 instance running Ubuntu 22.04

set -e  # Exit on error

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}================================${NC}"
echo -e "${GREEN}AWS EC2 Deployment - CMM Universal${NC}"
echo -e "${GREEN}================================${NC}"
echo ""

# Check if configuration exists
if [ ! -f ".env.deploy" ]; then
    echo -e "${RED}Error: .env.deploy file not found${NC}"
    echo "Please create .env.deploy with the following variables:"
    echo "  EC2_HOST=your-ec2-public-ip"
    echo "  EC2_USER=ubuntu"
    echo "  EC2_KEY_PATH=/path/to/your-key.pem"
    echo "  DEPLOY_PATH=/var/www/website-cmm-django"
    exit 1
fi

# Load configuration
source .env.deploy

# Validate configuration
if [ -z "$EC2_HOST" ] || [ -z "$EC2_USER" ] || [ -z "$EC2_KEY_PATH" ]; then
    echo -e "${RED}Error: Missing required configuration${NC}"
    exit 1
fi

# Check if SSH key exists
if [ ! -f "$EC2_KEY_PATH" ]; then
    echo -e "${RED}Error: SSH key not found at $EC2_KEY_PATH${NC}"
    exit 1
fi

# Set correct permissions for SSH key
chmod 400 "$EC2_KEY_PATH"

echo -e "${YELLOW}Connecting to EC2 instance...${NC}"
echo "Host: $EC2_HOST"
echo "User: $EC2_USER"
echo ""

# Function to run commands on EC2
run_on_ec2() {
    ssh -i "$EC2_KEY_PATH" "$EC2_USER@$EC2_HOST" "$@"
}

# 1. Update code from Git
echo -e "${GREEN}[1/7] Pulling latest code from Git...${NC}"
run_on_ec2 "cd $DEPLOY_PATH && git pull origin main"

# 2. Activate virtual environment and update dependencies
echo -e "${GREEN}[2/7] Installing dependencies...${NC}"
run_on_ec2 "cd $DEPLOY_PATH && source .venv/bin/activate && pip install -r requirements.txt --quiet"

# 3. Run database migrations
echo -e "${GREEN}[3/7] Running database migrations...${NC}"
run_on_ec2 "cd $DEPLOY_PATH/smile && source ../.venv/bin/activate && python manage.py migrate --noinput"

# 4. Collect static files
echo -e "${GREEN}[4/7] Collecting static files...${NC}"
run_on_ec2 "cd $DEPLOY_PATH/smile && source ../.venv/bin/activate && python manage.py collectstatic --noinput"

# 5. Run Django checks
echo -e "${GREEN}[5/7] Running Django checks...${NC}"
run_on_ec2 "cd $DEPLOY_PATH/smile && source ../.venv/bin/activate && python manage.py check --deploy"

# 6. Restart Gunicorn service
echo -e "${GREEN}[6/7] Restarting Gunicorn...${NC}"
run_on_ec2 "sudo systemctl restart cmm"

# 7. Check service status
echo -e "${GREEN}[7/7] Checking service status...${NC}"
run_on_ec2 "sudo systemctl is-active --quiet cmm && echo 'Service is running' || echo 'Service failed to start'"

# Wait a moment for service to start
sleep 2

# Final status check
if run_on_ec2 "sudo systemctl is-active --quiet cmm"; then
    echo ""
    echo -e "${GREEN}✓ Deployment successful!${NC}"
    echo ""
    echo "Website should be available at:"
    echo "  http://$EC2_HOST"
    echo "  https://cmm-universal.com"
    echo ""
    echo "To view logs:"
    echo "  sudo journalctl -u cmm -f"
    echo "  sudo tail -f /var/log/nginx/error.log"
else
    echo ""
    echo -e "${RED}✗ Deployment failed!${NC}"
    echo ""
    echo "Check logs with:"
    echo "  ssh -i $EC2_KEY_PATH $EC2_USER@$EC2_HOST"
    echo "  sudo journalctl -u cmm -n 50 --no-pager"
    exit 1
fi
