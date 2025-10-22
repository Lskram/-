"""
Management command to migrate data from Video_Recommended to YouTubeVideo
Run: python manage.py migrate_videos
"""
from django.core.management.base import BaseCommand
from videos.models import Video_Recommended
from pages.models import YouTubeVideo


class Command(BaseCommand):
    help = 'Migrate data from Video_Recommended to YouTubeVideo'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('Starting video migration...'))

        # Get all Video_Recommended entries
        old_videos = Video_Recommended.objects.all()

        if not old_videos.exists():
            self.stdout.write(self.style.WARNING('No videos found in Video_Recommended table'))
            return

        self.stdout.write(f'Found {old_videos.count()} videos to migrate')

        migrated_count = 0
        skipped_count = 0

        for old_video in old_videos:
            # Check if already migrated (by YouTube URL)
            if YouTubeVideo.objects.filter(youtube_url=old_video.song_url).exists():
                self.stdout.write(self.style.WARNING(f'⏭️  Skipped (already exists): {old_video.title}'))
                skipped_count += 1
                continue

            try:
                # Create new YouTubeVideo
                new_video = YouTubeVideo.objects.create(
                    title=old_video.title,
                    artist=old_video.artist if hasattr(old_video, 'artist') else '',
                    youtube_url=old_video.song_url,
                    description='',
                    position='recommended',  # Default position
                    order=0,
                    is_active=True,
                    tags='',
                )

                self.stdout.write(self.style.SUCCESS(f'✅ Migrated: {new_video.title}'))
                migrated_count += 1

            except Exception as e:
                self.stdout.write(self.style.ERROR(f'❌ Failed to migrate {old_video.title}: {str(e)}'))

        # Summary
        self.stdout.write(self.style.SUCCESS(f'\n📊 Migration Summary:'))
        self.stdout.write(self.style.SUCCESS(f'   ✅ Migrated: {migrated_count}'))
        self.stdout.write(self.style.WARNING(f'   ⏭️  Skipped: {skipped_count}'))
        self.stdout.write(self.style.SUCCESS(f'   📝 Total: {old_videos.count()}'))
        self.stdout.write(self.style.SUCCESS('\n🎉 Migration completed!'))
