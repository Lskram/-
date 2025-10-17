from django.contrib import admin
from django.utils.html import format_html
from .models import SiteSettings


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
