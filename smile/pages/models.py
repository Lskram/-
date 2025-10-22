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


class YouTubeVideo(models.Model):
    """
    🎬 YouTube Video Model - จัดการลิงก์ YouTube Videos
    เก็บ URL และข้อมูลวิดีโอ YouTube สำหรับแสดงผลบนเว็บไซต์
    """

    # 📝 Video Information
    title = models.CharField(
        max_length=255,
        verbose_name="ชื่อวิดีโอ",
        help_text="ชื่อวิดีโอที่จะแสดงบนเว็บไซต์"
    )

    youtube_url = models.URLField(
        verbose_name="YouTube URL",
        help_text="ลิงก์วิดีโอ YouTube (เช่น https://www.youtube.com/watch?v=xxxxx)"
    )

    youtube_id = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="YouTube Video ID",
        help_text="ID ของวิดีโอ (ระบบจะดึงอัตโนมัติจาก URL)"
    )

    description = models.TextField(
        blank=True,
        verbose_name="คำอธิบาย",
        help_text="คำอธิบายเกี่ยวกับวิดีโอ"
    )

    # 🎤 Artist Information
    artist = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="ศิลปิน/ผู้แสดง",
        help_text="ชื่อศิลปิน/ผู้แสดง (เช่น GIFT C YOU, Thailand Dan Smile)"
    )

    # 🎯 Display Settings
    position = models.CharField(
        max_length=50,
        choices=[
            ('featured', '🌟 วิดีโอเด่น (Featured)'),
            ('recommended', '📺 วิดีโอแนะนำ (Recommended)'),
            ('sidebar', '📌 Sidebar'),
            ('footer', '⬇️ Footer'),
        ],
        default='recommended',
        verbose_name="ตำแหน่งการแสดงผล",
        help_text="เลือกตำแหน่งที่ต้องการแสดงวิดีโอบนเว็บไซต์"
    )

    order = models.IntegerField(
        default=0,
        verbose_name="ลำดับการแสดงผล",
        help_text="เรียงลำดับการแสดงผล (เลขน้อย = แสดงก่อน)"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="เปิดใช้งาน",
        help_text="เลือกว่าจะให้แสดงวิดีโอนี้บนเว็บไซต์หรือไม่"
    )

    # 🎨 Thumbnail
    thumbnail = models.ImageField(
        upload_to='youtube/thumbnails/',
        blank=True,
        null=True,
        verbose_name="Thumbnail (ไม่บังคับ)",
        help_text="อัพโหลด Thumbnail เอง หรือระบบจะดึงจาก YouTube อัตโนมัติ"
    )

    # 🏷️ Tags & Category
    tags = models.CharField(
        max_length=255,
        blank=True,
        verbose_name="Tags",
        help_text="ป้ายกำกับ (คั่นด้วย comma เช่น music,dance,performance)"
    )

    # 🕒 Timestamps
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="วันที่สร้าง"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="อัพเดทล่าสุด"
    )

    class Meta:
        verbose_name = "🎬 YouTube Video"
        verbose_name_plural = "🎬 YouTube Videos"
        ordering = ['position', 'order', '-created_at']

    def __str__(self):
        return f"{self.title} ({self.position})"

    def save(self, *args, **kwargs):
        """Extract YouTube ID from URL automatically"""
        if self.youtube_url and not self.youtube_id:
            # Extract ID from various YouTube URL formats
            import re
            patterns = [
                r'(?:youtube\.com\/watch\?v=|youtu\.be\/)([^&\n?]*)',
                r'youtube\.com\/embed\/([^&\n?]*)',
            ]
            for pattern in patterns:
                match = re.search(pattern, self.youtube_url)
                if match:
                    self.youtube_id = match.group(1)
                    break
        super().save(*args, **kwargs)

    @property
    def embed_url(self):
        """Get YouTube embed URL"""
        if self.youtube_id:
            return f"https://www.youtube.com/embed/{self.youtube_id}"
        return None

    @property
    def thumbnail_url(self):
        """Get thumbnail URL (custom or YouTube default)"""
        if self.thumbnail:
            return self.thumbnail.url
        elif self.youtube_id:
            return f"https://img.youtube.com/vi/{self.youtube_id}/maxresdefault.jpg"
        return None


class MusicPlatform(models.Model):
    """
    🎵 Music Platform Model - จัดการลิงก์แพลตฟอร์มเพลง
    เก็บ URL และข้อมูลของแพลตฟอร์มสตรีมมิ่งเพลงต่างๆ เช่น Spotify, Apple Music, TIDAL, Joox, YouTube Music
    """

    # 🏷️ Platform Information
    PLATFORM_CHOICES = [
        ('spotify', '🎵 Spotify'),
        ('apple_music', '🍎 Apple Music'),
        ('tidal', '🌊 TIDAL'),
        ('joox', '🎧 Joox'),
        ('youtube_music', '▶️ YouTube Music'),
        ('other', '🎼 อื่นๆ'),
    ]

    platform_name = models.CharField(
        max_length=50,
        choices=PLATFORM_CHOICES,
        verbose_name="แพลตฟอร์ม",
        help_text="เลือกแพลตฟอร์มสตรีมมิ่งเพลง"
    )

    custom_name = models.CharField(
        max_length=100,
        blank=True,
        verbose_name="ชื่อกำหนดเอง",
        help_text="ชื่อที่จะแสดงบนเว็บไซต์ (ถ้าเว้นว่างจะใช้ชื่อแพลตฟอร์ม)"
    )

    platform_url = models.URLField(
        verbose_name="URL ของแพลตฟอร์ม",
        help_text="ลิงก์ไปยังหน้าโปรไฟล์หรือเพจของคุณในแพลตฟอร์ม"
    )

    # 🎨 Icon/Logo
    icon = models.ImageField(
        upload_to='platforms/icons/',
        blank=True,
        null=True,
        verbose_name="ไอคอน/โลโก้ (ไม่บังคับ)",
        help_text="อัพโหลดไอคอนของแพลตฟอร์ม (PNG โปร่งใส แนะนำ 128x128 pixels)"
    )

    # 🎯 Display Settings
    order = models.IntegerField(
        default=0,
        verbose_name="ลำดับการแสดงผล",
        help_text="เรียงลำดับการแสดงผล (เลขน้อย = แสดงก่อน)"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="เปิดใช้งาน",
        help_text="เลือกว่าจะให้แสดงแพลตฟอร์มนี้บนเว็บไซต์หรือไม่"
    )

    # 📝 Description
    description = models.TextField(
        blank=True,
        verbose_name="คำอธิบาย",
        help_text="คำอธิบายเกี่ยวกับแพลตฟอร์ม (ไม่บังคับ)"
    )

    # 🕒 Timestamps
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="วันที่สร้าง"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="อัพเดทล่าสุด"
    )

    class Meta:
        verbose_name = "🎵 Music Platform"
        verbose_name_plural = "🎵 Music Platforms"
        ordering = ['order', '-created_at']

    def __str__(self):
        display_name = self.custom_name if self.custom_name else self.get_platform_name_display()
        return f"{display_name} ({self.platform_url[:50]}...)"

    @property
    def display_name(self):
        """Get display name (custom or default platform name)"""
        return self.custom_name if self.custom_name else self.get_platform_name_display()

    @property
    def icon_url(self):
        """Get icon URL or None"""
        return self.icon.url if self.icon else None
