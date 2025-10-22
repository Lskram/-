"""
Management command to add initial music platform links
Run: python manage.py add_music_platforms
"""
from django.core.management.base import BaseCommand
from pages.models import MusicPlatform


class Command(BaseCommand):
    help = 'Add initial music platform links (Spotify, Apple Music, TIDAL, Joox, YouTube Music)'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('🎵 Adding music platform links...'))

        # Default platform URLs (you can change these to your actual artist pages)
        platforms_data = [
            {
                'platform_name': 'spotify',
                'platform_url': 'https://open.spotify.com/artist/YOUR_ARTIST_ID',
                'order': 1,
                'is_active': True,
            },
            {
                'platform_name': 'apple_music',
                'platform_url': 'https://music.apple.com/th/artist/YOUR_ARTIST_NAME',
                'order': 2,
                'is_active': True,
            },
            {
                'platform_name': 'tidal',
                'platform_url': 'https://tidal.com/browse/artist/YOUR_ARTIST_ID',
                'order': 3,
                'is_active': True,
            },
            {
                'platform_name': 'joox',
                'platform_url': 'https://www.joox.com/th/artist/YOUR_ARTIST_ID',
                'order': 4,
                'is_active': True,
            },
            {
                'platform_name': 'youtube_music',
                'platform_url': 'https://music.youtube.com/channel/YOUR_CHANNEL_ID',
                'order': 5,
                'is_active': True,
            },
        ]

        created_count = 0
        updated_count = 0
        skipped_count = 0

        for data in platforms_data:
            platform_name = data['platform_name']

            # Check if platform already exists
            existing = MusicPlatform.objects.filter(platform_name=platform_name).first()

            if existing:
                # Update existing platform
                for key, value in data.items():
                    setattr(existing, key, value)
                existing.save()

                self.stdout.write(self.style.SUCCESS(f'✅ Updated: {existing.get_platform_name_display()}'))
                self.stdout.write(self.style.SUCCESS(f'   URL: {existing.platform_url}'))
                updated_count += 1
            else:
                # Create new platform
                platform = MusicPlatform.objects.create(**data)
                self.stdout.write(self.style.SUCCESS(f'✅ Created: {platform.get_platform_name_display()}'))
                self.stdout.write(self.style.SUCCESS(f'   URL: {platform.platform_url}'))
                created_count += 1

        # Summary
        self.stdout.write(self.style.SUCCESS(f'\n📊 Summary:'))
        self.stdout.write(self.style.SUCCESS(f'   ✅ Created: {created_count}'))
        self.stdout.write(self.style.SUCCESS(f'   🔄 Updated: {updated_count}'))
        self.stdout.write(self.style.SUCCESS(f'   📝 Total: {MusicPlatform.objects.count()}'))

        self.stdout.write(self.style.WARNING(f'\n⚠️  Please update the URLs in the admin panel:'))
        self.stdout.write(self.style.WARNING(f'   https://cmm-universal.com/admin/pages/musicplatform/'))
        self.stdout.write(self.style.SUCCESS('\n🎉 Music platforms added successfully!'))
