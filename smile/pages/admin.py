from django.contrib import admin
from django.utils.html import format_html
from .models import SiteSettings, YouTubeVideo, MusicPlatform


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    """
    🌐 Site Settings Admin Configuration
    จัดการการตั้งค่าเว็บไซต์ทั่วไป
    """

    list_display = [
        'site',
        'site_name',
        'favicon_preview',
        'logo_preview',
        'has_og_image',
        'updated_at'
    ]

    list_filter = ['site', 'created_at', 'updated_at']

    search_fields = ['site_name', 'site_description']

    readonly_fields = [
        'favicon_preview_large',
        'logo_preview_large',
        'og_image_preview_large',
        'created_at',
        'updated_at'
    ]

    fieldsets = (
        ('🌐 เว็บไซต์', {
            'fields': ('site', 'site_name', 'site_description')
        }),
        ('🎨 Favicon & Logo', {
            'fields': (
                'favicon',
                'favicon_preview_large',
                'logo',
                'logo_preview_large',
            ),
            'description': 'อัพโหลด Favicon และ Logo สำหรับเว็บไซต์'
        }),
        ('📱 Open Graph Image (สำหรับแชร์ Social Media)', {
            'fields': (
                'og_image',
                'og_image_preview_large',
            ),
            'description': 'รูปภาพที่แสดงเมื่อแชร์ลิงก์บน Facebook, LINE, Twitter'
        }),
        ('🔗 Social Media Links', {
            'fields': (
                'facebook_url',
                'instagram_url',
                'twitter_url',
                'youtube_url',
                'tiktok_url',
            ),
            'classes': ('collapse',),  # ซ่อนโดย default
        }),
        ('📊 Analytics & Verification', {
            'fields': (
                'google_analytics_id',
                'google_site_verification',
                'facebook_domain_verification',
            ),
            'classes': ('collapse',),
        }),
        ('🕒 เวลา', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    # =========== Custom Display Methods ===========

    def favicon_preview(self, obj):
        """แสดง preview ของ favicon ในรายการ"""
        if obj.favicon:
            return format_html(
                '<img src="{}" style="width: 32px; height: 32px; object-fit: contain; background: #f0f0f0; padding: 4px; border-radius: 4px;" />',
                obj.favicon.url
            )
        return '—'
    favicon_preview.short_description = 'Favicon Preview'

    def logo_preview(self, obj):
        """แสดง preview ของ logo ในรายการ"""
        if obj.logo:
            return format_html(
                '<img src="{}" style="max-width: 100px; max-height: 40px; object-fit: contain;" />',
                obj.logo.url
            )
        return '—'
    logo_preview.short_description = 'Logo Preview'

    def has_og_image(self, obj):
        """แสดงสถานะว่ามี OG Image หรือไม่"""
        if obj.og_image:
            return format_html(
                '<span style="color: green; font-weight: bold;">✓ มี</span>'
            )
        return format_html(
            '<span style="color: red;">✗ ไม่มี</span>'
        )
    has_og_image.short_description = 'OG Image'

    # =========== Large Preview Methods ===========

    def favicon_preview_large(self, obj):
        """แสดง preview ของ favicon ขนาดใหญ่"""
        if obj.favicon:
            return format_html(
                '<div style="margin-top: 10px;">'
                '<img src="{}" style="max-width: 128px; max-height: 128px; object-fit: contain; '
                'background: #f9f9f9; padding: 20px; border: 2px solid #ddd; border-radius: 8px;" />'
                '<p style="margin-top: 10px; color: #666; font-size: 12px;">'
                'ขนาดแนะนำ: 32x32 หรือ 64x64 pixels<br>'
                'ไฟล์: {}'
                '</p>'
                '</div>',
                obj.favicon.url,
                obj.favicon.name.split('/')[-1]
            )
        return format_html('<p style="color: #999;">ยังไม่ได้อัพโหลด Favicon</p>')
    favicon_preview_large.short_description = 'Preview Favicon'

    def logo_preview_large(self, obj):
        """แสดง preview ของ logo ขนาดใหญ่"""
        if obj.logo:
            return format_html(
                '<div style="margin-top: 10px;">'
                '<img src="{}" style="max-width: 300px; max-height: 150px; object-fit: contain; '
                'background: #f9f9f9; padding: 20px; border: 2px solid #ddd; border-radius: 8px;" />'
                '<p style="margin-top: 10px; color: #666; font-size: 12px;">'
                'ไฟล์: {}'
                '</p>'
                '</div>',
                obj.logo.url,
                obj.logo.name.split('/')[-1]
            )
        return format_html('<p style="color: #999;">ยังไม่ได้อัพโหลด Logo</p>')
    logo_preview_large.short_description = 'Preview Logo'

    def og_image_preview_large(self, obj):
        """แสดง preview ของ OG image ขนาดใหญ่"""
        if obj.og_image:
            return format_html(
                '<div style="margin-top: 10px;">'
                '<img src="{}" style="max-width: 600px; max-height: 315px; object-fit: contain; '
                'background: #f9f9f9; padding: 10px; border: 2px solid #ddd; border-radius: 8px;" />'
                '<p style="margin-top: 10px; color: #666; font-size: 12px;">'
                'ขนาดแนะนำ: 1200x630 pixels<br>'
                'ไฟล์: {}'
                '</p>'
                '</div>',
                obj.og_image.url,
                obj.og_image.name.split('/')[-1]
            )
        return format_html('<p style="color: #999;">ยังไม่ได้อัพโหลด OG Image</p>')
    og_image_preview_large.short_description = 'Preview OG Image'

    def save_model(self, request, obj, form, change):
        """บันทึกโมเดลและแสดงข้อความสำเร็จ"""
        super().save_model(request, obj, form, change)
        if change:
            self.message_user(request, f'✅ อัพเดทการตั้งค่าเว็บไซต์ "{obj.site_name}" สำเร็จ')
        else:
            self.message_user(request, f'✅ สร้างการตั้งค่าเว็บไซต์ "{obj.site_name}" สำเร็จ')


@admin.register(YouTubeVideo)
class YouTubeVideoAdmin(admin.ModelAdmin):
    """
    🎬 YouTube Video Admin Configuration
    จัดการวิดีโอ YouTube ที่แสดงผลบนเว็บไซต์
    """

    list_display = [
        'title',
        'artist',
        'video_preview',
        'position',
        'order',
        'is_active',
        'youtube_url_short',
        'updated_at'
    ]

    list_filter = ['position', 'is_active', 'created_at', 'updated_at']

    search_fields = ['title', 'artist', 'description', 'tags', 'youtube_url']

    list_editable = ['position', 'order', 'is_active']

    readonly_fields = [
        'youtube_id',
        'embed_preview',
        'thumbnail_preview',
        'created_at',
        'updated_at'
    ]

    fieldsets = (
        ('📝 ข้อมูลวิดีโอ', {
            'fields': ('title', 'artist', 'youtube_url', 'youtube_id', 'description')
        }),
        ('🎯 การแสดงผล', {
            'fields': ('position', 'order', 'is_active'),
            'description': 'กำหนดตำแหน่งและลำดับการแสดงผล'
        }),
        ('🎨 Thumbnail & Preview', {
            'fields': (
                'thumbnail',
                'thumbnail_preview',
                'embed_preview',
            ),
            'classes': ('collapse',),
        }),
        ('🏷️ Tags', {
            'fields': ('tags',),
            'classes': ('collapse',),
        }),
        ('🕒 เวลา', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    # =========== Custom Display Methods ===========

    def video_preview(self, obj):
        """แสดง thumbnail ย่อของวิดีโอ"""
        if obj.thumbnail_url:
            return format_html(
                '<img src="{}" style="width: 120px; height: 68px; object-fit: cover; border-radius: 4px;" />',
                obj.thumbnail_url
            )
        return '—'
    video_preview.short_description = '🖼️ Preview'

    def youtube_url_short(self, obj):
        """แสดง YouTube URL แบบสั้น"""
        if obj.youtube_id:
            return format_html(
                '<a href="{}" target="_blank" style="color: #FF0000; font-weight: bold;">▶ ดูใน YouTube</a>',
                obj.youtube_url
            )
        return obj.youtube_url[:50] + '...' if len(obj.youtube_url) > 50 else obj.youtube_url
    youtube_url_short.short_description = '🔗 YouTube Link'

    def thumbnail_preview(self, obj):
        """แสดง preview ของ thumbnail"""
        if obj.thumbnail_url:
            return format_html(
                '<div style="margin-top: 10px;">'
                '<img src="{}" style="max-width: 480px; max-height: 270px; object-fit: contain; '
                'border: 2px solid #ddd; border-radius: 8px;" />'
                '<p style="margin-top: 10px; color: #666; font-size: 12px;">'
                'Thumbnail URL: {}'
                '</p>'
                '</div>',
                obj.thumbnail_url,
                obj.thumbnail_url
            )
        return format_html('<p style="color: #999;">ไม่มี Thumbnail</p>')
    thumbnail_preview.short_description = '🖼️ Thumbnail Preview'

    def embed_preview(self, obj):
        """แสดง YouTube embed player"""
        if obj.embed_url:
            return format_html(
                '<div style="margin-top: 10px;">'
                '<iframe width="560" height="315" src="{}" '
                'frameborder="0" allow="accelerometer; autoplay; clipboard-write; '
                'encrypted-media; gyroscope; picture-in-picture" allowfullscreen '
                'style="border-radius: 8px; border: 2px solid #ddd;"></iframe>'
                '<p style="margin-top: 10px; color: #666; font-size: 12px;">'
                'Embed URL: {}<br>'
                'YouTube ID: {}'
                '</p>'
                '</div>',
                obj.embed_url,
                obj.embed_url,
                obj.youtube_id
            )
        return format_html('<p style="color: #999;">ไม่สามารถแสดง embed player ได้</p>')
    embed_preview.short_description = '📺 YouTube Player Preview'

    def save_model(self, request, obj, form, change):
        """บันทึกโมเดลและแสดงข้อความสำเร็จ"""
        super().save_model(request, obj, form, change)
        if change:
            self.message_user(request, f'✅ อัพเดทวิดีโอ "{obj.title}" สำเร็จ')
        else:
            self.message_user(request, f'✅ เพิ่มวิดีโอ "{obj.title}" สำเร็จ')


@admin.register(MusicPlatform)
class MusicPlatformAdmin(admin.ModelAdmin):
    """
    🎵 Music Platform Admin Configuration
    จัดการลิงก์แพลตฟอร์มสตรีมมิ่งเพลง (Spotify, Apple Music, TIDAL, Joox, YouTube Music)
    """

    list_display = [
        'icon_preview_small',
        'display_name',
        'platform_name',
        'platform_url_display',
        'order',
        'is_active',
        'updated_at'
    ]

    list_filter = ['platform_name', 'is_active', 'created_at', 'updated_at']

    search_fields = ['custom_name', 'platform_url', 'description']

    list_editable = ['order', 'is_active']

    readonly_fields = [
        'icon_preview_large',
        'created_at',
        'updated_at'
    ]

    fieldsets = (
        ('🎵 ข้อมูลแพลตฟอร์ม', {
            'fields': ('platform_name', 'custom_name', 'platform_url', 'description')
        }),
        ('🎨 ไอคอน', {
            'fields': ('icon', 'icon_preview_large'),
            'description': 'อัพโหลดไอคอนของแพลตฟอร์ม (PNG โปร่งใส แนะนำ 128x128 pixels)'
        }),
        ('🎯 การแสดงผล', {
            'fields': ('order', 'is_active'),
            'description': 'กำหนดลำดับและสถานะการแสดงผล'
        }),
        ('🕒 เวลา', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    # =========== Custom Display Methods ===========

    def icon_preview_small(self, obj):
        """แสดง icon ขนาดเล็กในรายการ"""
        if obj.icon:
            return format_html(
                '<img src="{}" style="width: 32px; height: 32px; object-fit: contain; background: #f0f0f0; padding: 4px; border-radius: 4px;" />',
                obj.icon.url
            )
        # Default platform icons (emoji fallback)
        platform_icons = {
            'spotify': '🎵',
            'apple_music': '🍎',
            'tidal': '🌊',
            'joox': '🎧',
            'youtube_music': '▶️',
            'other': '🎼'
        }
        icon_emoji = platform_icons.get(obj.platform_name, '🎼')
        return format_html(
            '<div style="width: 32px; height: 32px; display: flex; align-items: center; justify-content: center; font-size: 20px;">{}</div>',
            icon_emoji
        )
    icon_preview_small.short_description = '🎨 Icon'

    def platform_url_display(self, obj):
        """แสดง URL แบบเต็มพร้อมปุ่มต่างๆ"""
        # ตัด URL ให้สั้นลงถ้ายาวเกิน 50 ตัวอักษร
        url_display = obj.platform_url
        if len(url_display) > 60:
            url_display = url_display[:57] + '...'

        # URL สำหรับแก้ไข
        edit_url = f'/admin/pages/musicplatform/{obj.pk}/change/'

        return format_html(
            '<div style="display: flex; align-items: center; gap: 8px;">'
            '<code style="background: #f5f5f5; padding: 6px 10px; border-radius: 4px; font-size: 11px; color: #333; max-width: 350px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap;" title="{}">{}</code>'
            '<a href="{}" target="_blank" style="color: #0066cc; font-size: 18px; text-decoration: none;" title="เปิดลิงก์">🔗</a>'
            '<button onclick="navigator.clipboard.writeText(\'{}\'); alert(\'คัดลอก URL แล้ว!\');" '
            'style="background: #4CAF50; color: white; border: none; padding: 4px 8px; border-radius: 4px; cursor: pointer; font-size: 11px;" '
            'title="คัดลอก URL">📋 Copy</button>'
            '<a href="{}" style="background: #2196F3; color: white; padding: 4px 10px; border-radius: 4px; text-decoration: none; font-size: 11px; font-weight: 600;" '
            'title="แก้ไข URL">✏️ แก้ไข</a>'
            '</div>',
            obj.platform_url,  # title สำหรับ tooltip แสดง URL เต็ม
            url_display,  # URL ที่แสดง (อาจถูกตัดสั้น)
            obj.platform_url,  # href สำหรับเปิดลิงก์
            obj.platform_url,  # URL สำหรับคัดลอก
            edit_url  # URL สำหรับแก้ไข
        )
    platform_url_display.short_description = '🔗 Platform URL'

    def icon_preview_large(self, obj):
        """แสดง preview ของ icon ขนาดใหญ่"""
        if obj.icon:
            return format_html(
                '<div style="margin-top: 10px;">'
                '<img src="{}" style="max-width: 128px; max-height: 128px; object-fit: contain; '
                'background: #f9f9f9; padding: 20px; border: 2px solid #ddd; border-radius: 8px;" />'
                '<p style="margin-top: 10px; color: #666; font-size: 12px;">'
                'ขนาดแนะนำ: 128x128 pixels (PNG โปร่งใส)<br>'
                'ไฟล์: {}'
                '</p>'
                '</div>',
                obj.icon.url,
                obj.icon.name.split('/')[-1]
            )
        return format_html('<p style="color: #999;">ยังไม่ได้อัพโหลดไอคอน (จะใช้ไอคอน Default)</p>')
    icon_preview_large.short_description = '🖼️ Icon Preview'

    def save_model(self, request, obj, form, change):
        """บันทึกโมเดลและแสดงข้อความสำเร็จ"""
        super().save_model(request, obj, form, change)
        platform_display = obj.display_name
        if change:
            self.message_user(request, f'✅ อัพเดทแพลตฟอร์ม "{platform_display}" สำเร็จ')
        else:
            self.message_user(request, f'✅ เพิ่มแพลตฟอร์ม "{platform_display}" สำเร็จ')
