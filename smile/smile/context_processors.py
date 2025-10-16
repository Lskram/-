# ================================================
# Context Processors for SEO
# ================================================
import json
from django.conf import settings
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

    return {
        'SEO_META': meta,
        'SEO_OG': og,
        'SEO_TWITTER': twitter,
        'SEO_SCHEMAS': schemas,
        'SEO_SCHEMAS_JSON': json.dumps(schemas, ensure_ascii=False),
        'SITE_NAME': seo.SITE_NAME,
        'SITE_URL': seo.SITE_URL,
        'FACEBOOK_APP_ID': seo.FACEBOOK_APP_ID,
        'GOOGLE_ANALYTICS_ID': seo.GOOGLE_ANALYTICS_ID,
        'GOOGLE_SITE_VERIFICATION': seo.GOOGLE_SITE_VERIFICATION,
        'FACEBOOK_DOMAIN_VERIFICATION': seo.FACEBOOK_DOMAIN_VERIFICATION,
        'SOCIAL_MEDIA_HASHTAGS': seo.SOCIAL_MEDIA_HASHTAGS,
        'HASHTAGS_STRING': seo.HASHTAGS_STRING,
    }
