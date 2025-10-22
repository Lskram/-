#!/bin/bash
# ================================================
# Docker Entrypoint Script - CMM Universal
# ================================================

set -e

echo "🚀 Starting CMM Universal..."

# Wait for database (if using PostgreSQL)
if [ "$DATABASE_URL" ]; then
    echo "⏳ Waiting for PostgreSQL..."
    while ! nc -z db 5432; do
        sleep 0.1
    done
    echo "✅ PostgreSQL is ready!"
fi

# Change to app directory
cd /app/smile

# Run migrations
echo "🔄 Running database migrations..."
python manage.py migrate --noinput

# Collect static files
echo "📦 Collecting static files..."
python manage.py collectstatic --noinput --clear

# Create superuser (if needed)
if [ "$DJANGO_SUPERUSER_USERNAME" ]; then
    echo "👤 Creating superuser..."
    python manage.py shell << END
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='$DJANGO_SUPERUSER_USERNAME').exists():
    User.objects.create_superuser(
        username='$DJANGO_SUPERUSER_USERNAME',
        email='$DJANGO_SUPERUSER_EMAIL',
        password='$DJANGO_SUPERUSER_PASSWORD'
    )
    print('✅ Superuser created!')
else:
    print('ℹ️  Superuser already exists')
END
fi

echo "✅ CMM Universal is ready!"

# Execute command
exec "$@"
