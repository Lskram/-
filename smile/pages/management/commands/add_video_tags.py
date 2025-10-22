"""
Management command to add SEO-friendly tags to existing YouTubeVideo entries
Run: python manage.py add_video_tags
"""
from django.core.management.base import BaseCommand
from pages.models import YouTubeVideo


class Command(BaseCommand):
    help = 'Add SEO-friendly tags to existing YouTube videos'

    # 🏷️ SEO Tags mapping based on video title/content
    VIDEO_TAGS = {
        # General tags for all videos
        'default': [
            'Thai Pop',
            'T-Pop',
            'เพลงไทย',
            'ศิลปินไทย',
            'นักร้องไทย',
            'CMM',
            'Crystal Music Media',
        ],

        # Specific tags based on keywords in title
        'GIFT C YOU': [
            'GIFT C YOU',
            'Gift C You',
            'GIFTcyou',
            'Gift Girly Berry',
            'GiftGirlyBerry',
        ],

        'Thailand Dan Smile': [
            'Thailand Dan Smile',
            'ThailandDanSmile',
            'Thai Dan Smile',
            'แดนสไมล์',
        ],

        'dance': [
            'dance',
            'dance performance',
            'choreography',
            'เพลงแดนซ์',
            'performance',
            'dance cover',
        ],

        'MV|Official|Music Video': [
            'MV',
            'Music Video',
            'Official MV',
            'มิวสิกวิดีโอ',
            'วิดีโอเพลง',
        ],

        'เสียงของหัวใจ|Lubb-d-upp': [
            'เสียงของหัวใจ',
            'Lubb-d-upp',
            'ballad',
            'love song',
            'เพลงรัก',
            'เพลงบัลลาด',
        ],

        'ไมค์หมดหนี้|มหาโชค': [
            'ไมค์หมดหนี้',
            'มหาโชค',
            'เพลงใหม่',
            'ซิงเกิลใหม่',
        ],
    }

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('Starting SEO tags addition...'))

        videos = YouTubeVideo.objects.all()

        if not videos.exists():
            self.stdout.write(self.style.WARNING('No videos found'))
            return

        self.stdout.write(f'Found {videos.count()} videos to process')

        updated_count = 0
        skipped_count = 0

        for video in videos:
            # Check if already has tags
            if video.tags:
                self.stdout.write(self.style.WARNING(f'⏭️  Skipped (already has tags): {video.title}'))
                skipped_count += 1
                continue

            # Generate tags based on video title and content
            tags = self._generate_tags_for_video(video)

            if tags:
                video.tags = tags
                video.save()
                self.stdout.write(self.style.SUCCESS(f'✅ Updated: {video.title}'))
                self.stdout.write(self.style.SUCCESS(f'   Tags: {tags}'))
                updated_count += 1
            else:
                self.stdout.write(self.style.WARNING(f'⚠️  No tags generated for: {video.title}'))

        # Summary
        self.stdout.write(self.style.SUCCESS(f'\n📊 Summary:'))
        self.stdout.write(self.style.SUCCESS(f'   ✅ Updated: {updated_count}'))
        self.stdout.write(self.style.WARNING(f'   ⏭️  Skipped: {skipped_count}'))
        self.stdout.write(self.style.SUCCESS(f'   📝 Total: {videos.count()}'))
        self.stdout.write(self.style.SUCCESS('\n🎉 Tags addition completed!'))

    def _generate_tags_for_video(self, video):
        """Generate SEO tags based on video title and content"""
        tags_set = set()

        # Always add default tags
        tags_set.update(self.VIDEO_TAGS['default'])

        # Add artist if available
        if video.artist:
            tags_set.add(video.artist)

        # Search for keywords in title and add relevant tags
        title_lower = video.title.lower()

        for keyword, keyword_tags in self.VIDEO_TAGS.items():
            if keyword == 'default':
                continue

            # Check if any keyword matches (support multiple keywords with |)
            keywords = keyword.split('|')
            if any(kw.lower() in title_lower for kw in keywords):
                tags_set.update(keyword_tags)

        # Convert to comma-separated string
        tags_list = sorted(list(tags_set))
        return ','.join(tags_list)
