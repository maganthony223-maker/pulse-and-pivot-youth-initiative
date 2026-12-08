from django.contrib import admin
from django.utils.html import format_html
from .models import ContactMessage, GalleryImage, Program, SiteSettings, TeamMember

admin.site.site_header = "Pulse and Pivot Admin"
admin.site.site_title = "Pulse and Pivot"
admin.site.index_title = "Manage your website"


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Branding", {"fields": ("site_name", "tagline", "logo")}),
        ("Home page top section", {"fields": ("hero_title", "hero_subtitle", "hero_image")}),
        ("About", {"fields": ("short_description", "full_summary", "vision", "mission", "about_image")}),
        ("Contact details", {"fields": ("email", "phone_1", "phone_2", "address")}),
        ("Social media links (leave blank to hide)", {"fields": ("tiktok", "facebook", "instagram", "whatsapp", "youtube", "twitter_x")}),
        ("Footer", {"fields": ("footer_note",)}),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        from django.shortcuts import redirect
        obj = SiteSettings.load()
        return redirect("admin:core_sitesettings_change", obj.pk)


@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_active", "thumb")
    list_editable = ("order", "is_active")
    prepopulated_fields = {"slug": ("title",)}

    @admin.display(description="Image")
    def thumb(self, obj):
        return format_html('<img src="{}" style="height:36px;border-radius:6px">', obj.image.url) if obj.image else "-"


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ("__str__", "order", "is_active", "thumb")
    list_editable = ("order", "is_active")

    @admin.display(description="Photo")
    def thumb(self, obj):
        return format_html('<img src="{}" style="height:36px;border-radius:6px">', obj.image.url)


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("name", "role", "order", "is_active")
    list_editable = ("order", "is_active")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created", "is_read")
    list_filter = ("is_read",)
    readonly_fields = ("name", "email", "message", "created")

    def has_add_permission(self, request):
        return False
