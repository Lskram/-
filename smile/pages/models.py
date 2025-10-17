from django.db import models
from django.contrib.sites.models import Site


class SiteSettings(models.Model):
    """
    🌐 Site Settings Model - การตั้งค่าเว็บไซต์ทั่วไป
    เก็บการตั้งค่าต่างๆ ของเว็บไซต์ เช่น Favicon, Logo, Social Media Links
    """
    site = models.OneToOneField(
        Site,
        on_delete=models.CASCADE,
        verbose_name="เว็บไซต์",
        related_name="settings",
        help_text="เชื่อมโยงกับเว็บไซต์ใน Django Sites Framework"
    )

    # 🎨 Favicon & Logos
    favicon = models.ImageField(
        upload_to='site/favicon/',
        blank=True,
        null=True,
        verbose_name="Favicon (Icon เว็บไซต์)",
        help_text="รูปภาพ icon ขนาด 32x32 หรือ 64x64 pixels (รองรับ .ico, .png, .jpg)"
    )

    logo = models.ImageField(
        upload_to='site/logos/',
        blank=True,
        null=True,
        verbose_name="Logo หลัก",
        help_text="Logo หลักของเว็บไซต์ (แนะนำ PNG โปร่งใส)"
    )

    # 📱 Social Media Icons & OG Image
    og_image = models.ImageField(
        upload_to='site/og_images/',
        blank=True,
        null=True,
        verbose_name="Open Graph Image",
        help_text="รูปภาพสำหรับแชร์บน Facebook, LINE, Twitter (แนะนำขนาด 1200x630 pixels)"
    )

    # 📝 Site Information
    site_name = models.CharField(
        max_length=255,
        default="Crystal Music & Media",
        verbose_name="ชื่อเว็บไซต์",
        help_text="ชื่อเว็บไซต์ที่แสดงใน Title และ SEO"
    )

    site_description = models.TextField(
        blank=True,
        verbose_name="คำอธิบายเว็บไซต์",
        help_text="คำอธิบายสำหรับ SEO meta description"
    )

    # 🔗 Social Media Links
    facebook_url = models.URLField(blank=True, verbose_name="Facebook URL")
    instagram_url = models.URLField(blank=True, verbose_name="Instagram URL")
    twitter_url = models.URLField(blank=True, verbose_name="Twitter/X URL")
    youtube_url = models.URLField(blank=True, verbose_name="YouTube URL")
    tiktok_url = models.URLField(blank=True, verbose_name="TikTok URL")

    # 📊 Analytics & Verification
    google_analytics_id = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="Google Analytics ID",
        help_text="รูปแบบ: G-XXXXXXXXXX หรือ UA-XXXXXXXXX-X"
    )

    google_site_verification = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Google Search Console Verification Code",
        help_text="รหัส verification จาก Google Search Console"
    )

    facebook_domain_verification = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="Facebook Domain Verification Code",
        help_text="รหัส verification จาก Facebook Business Manager"
    )

    # 🕒 Timestamps
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="วันที่สร้าง")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="อัพเดทล่าสุด")

    class Meta:
        verbose_name = "⚙️ การตั้งค่าเว็บไซต์"
        verbose_name_plural = "⚙️ การตั้งค่าเว็บไซต์"
        ordering = ['site']

    def __str__(self):
        return f"การตั้งค่าเว็บไซต์: {self.site.name}"

    @property
    def favicon_url(self):
        """ส่งคืน URL ของ favicon หรือ None"""
        return self.favicon.url if self.favicon else None

    @property
    def logo_url(self):
        """ส่งคืน URL ของ logo หรือ None"""
        return self.logo.url if self.logo else None

    @property
    def og_image_url(self):
        """ส่งคืน URL ของ OG image หรือ None"""
        return self.og_image.url if self.og_image else None
