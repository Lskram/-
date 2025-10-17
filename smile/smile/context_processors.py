# ================================================
# Context Processors for SEO
# ================================================
import json
from django.conf import settings
from django.contrib.sites.models import Site
from . import seo

def seo_context(request):
    """
    Add SEO data to all templates
    """
    # Get current URL
    current_url = request.build_absolute_uri()

    # Build meta data
    meta = seo.DEFAULT_META.copy()
    og = seo.DEFAULT_OG.copy()
    twitter = seo.DEFAULT_TWITTER.copy()

    # Add URL to OG tags
    og['url'] = current_url

    # Combine schemas
    schemas = [
        seo.ORGANIZATION_SCHEMA,
        seo.SERVICES_SCHEMA,
    ]

    # 🌐 Get Site Settings (Favicon, Logo, OG Image, etc.)
    site_settings = None
    try:
        current_site = Site.objects.get_current()
        site_settings = getattr(current_site, 'settings', None)
    except Exception:
        pass

    # Override SEO values with SiteSettings if available
    if site_settings:
        if site_settings.og_image:
            og['image'] = request.build_absolute_uri(site_settings.og_image.url)
        if site_settings.google_analytics_id:
            google_analytics_id = site_settings.google_analytics_id
        else:
            google_analytics_id = seo.GOOGLE_ANALYTICS_ID
        if site_settings.google_site_verification:
            google_site_verification = site_settings.google_site_verification
        else:
            google_site_verification = seo.GOOGLE_SITE_VERIFICATION
        if site_settings.facebook_domain_verification:
            facebook_domain_verification = site_settings.facebook_domain_verification
        else:
            facebook_domain_verification = seo.FACEBOOK_DOMAIN_VERIFICATION
    else:
        google_analytics_id = seo.GOOGLE_ANALYTICS_ID
        google_site_verification = seo.GOOGLE_SITE_VERIFICATION
        facebook_domain_verification = seo.FACEBOOK_DOMAIN_VERIFICATION

    return {
        'SEO_META': meta,
        'SEO_OG': og,
        'SEO_TWITTER': twitter,
        'SEO_SCHEMAS': schemas,
        'SEO_SCHEMAS_JSON': json.dumps(schemas, ensure_ascii=False),
        'SITE_NAME': seo.SITE_NAME,
        'SITE_URL': seo.SITE_URL,
        'FACEBOOK_APP_ID': seo.FACEBOOK_APP_ID,
        'GOOGLE_ANALYTICS_ID': google_analytics_id,
        'GOOGLE_SITE_VERIFICATION': google_site_verification,
        'FACEBOOK_DOMAIN_VERIFICATION': facebook_domain_verification,
        'SOCIAL_MEDIA_HASHTAGS': seo.SOCIAL_MEDIA_HASHTAGS,
        'HASHTAGS_STRING': seo.HASHTAGS_STRING,
        # 🌐 Site Settings (Favicon, Logo, etc.)
        'SITE_SETTINGS': site_settings,
    }
