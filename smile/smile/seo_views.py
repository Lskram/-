# ================================================
# SEO Views - Robots.txt & Sitemap
# ================================================
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.utils import timezone
from . import seo

def robots_txt(request):
    """
    Generate robots.txt file
    """
    lines = [
        "User-agent: *",
        "Allow: /",
        "",
        "# Sitemaps",
        f"Sitemap: {seo.SITE_URL}/sitemap.xml",
        "",
        "# Disallow sensitive areas",
        "Disallow: /admin/",
        "Disallow: /api/",
        "Disallow: /static/admin/",
        "",
        "# Allow search engines to crawl all images",
        "Allow: /static/",
        "Allow: /media/",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")


def sitemap_xml(request):
    """
    Generate sitemap.xml file
    """
    # Get current date
    today = timezone.now().strftime('%Y-%m-%d')

    # Define URLs to include in sitemap
    urls = [
        {
            'loc': f'{seo.SITE_URL}/',
            'lastmod': today,
            'changefreq': 'daily',
            'priority': '1.0',
        },
        # Add more pages here as needed
        # Example:
        # {
        #     'loc': f'{seo.SITE_URL}/artists/',
        #     'lastmod': today,
        #     'changefreq': 'weekly',
        #     'priority': '0.8',
        # },
    ]

    # Generate XML
    xml_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
'''

    for url in urls:
        xml_content += f'''
    <url>
        <loc>{url['loc']}</loc>
        <lastmod>{url['lastmod']}</lastmod>
        <changefreq>{url['changefreq']}</changefreq>
        <priority>{url['priority']}</priority>
    </url>'''

    xml_content += '\n</urlset>'

    return HttpResponse(xml_content, content_type="application/xml")
