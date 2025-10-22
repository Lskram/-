# ================================================
# Sitemap Configuration - Crystal Music & Media
# ================================================
from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from datetime import datetime


class StaticViewSitemap(Sitemap):
    """Sitemap for static pages"""
    priority = 0.8
    changefreq = 'weekly'

    def items(self):
        # Return list of static page names
        return ['black_page']  # Add more static pages as needed

    def location(self, item):
        return reverse(item)

    def lastmod(self, item):
        # Return last modified date
        return datetime.now()


class VideoSitemap(Sitemap):
    """Sitemap for video pages"""
    priority = 0.7
    changefreq = 'daily'

    def items(self):
        # If you have Video model, uncomment this:
        # from videos.models import Video
        # return Video.objects.filter(is_published=True).order_by('-created_at')

        # For now, return empty list
        return []

    def location(self, item):
        # Return URL for each video
        # return reverse('video_detail', args=[item.slug])
        return '/'

    def lastmod(self, item):
        # Return last modified date from model
        # return item.updated_at
        return datetime.now()


# Sitemap index dictionary
sitemaps = {
    'static': StaticViewSitemap,
    'videos': VideoSitemap,
}
