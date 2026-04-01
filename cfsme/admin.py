from django.contrib import admin
from .models import (
    CfsmeUser, CfsmeCategory, CfsmeTag, CfsmeMedia,
    CfsmeStaticPage, CfsmeDynamicPage, CfsmeComment,
    CfsmeSiteSettings
)

@admin.register(CfsmeUser)
class CfsmeUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'full_name', 'email', 'last_login', 'created_at')
    search_fields = ('username', 'full_name', 'email')
    readonly_fields = ('last_login', 'created_at', 'updated_at')

@admin.register(CfsmeCategory)
class CfsmeCategoryAdmin(admin.ModelAdmin):
    list_display = ('name_id', 'name_en', 'slug', 'parent', 'order', 'is_active')
    list_filter = ('is_active', 'show_in_menu')
    search_fields = ('name_id', 'name_en', 'slug')
    prepopulated_fields = {'slug': ('name_id',)}

@admin.register(CfsmeTag)
class CfsmeTagAdmin(admin.ModelAdmin):
    list_display = ('name_id', 'name_en', 'slug', 'created_at')
    search_fields = ('name_id', 'name_en')
    prepopulated_fields = {'slug': ('name_id',)}

@admin.register(CfsmeMedia)
class CfsmeMediaAdmin(admin.ModelAdmin):
    list_display = ('file_name', 'file_type', 'file_size', 'uploaded_at', 'is_public')
    list_filter = ('file_type', 'is_public', 'uploaded_at')
    search_fields = ('file_name', 'alt_text')
    readonly_fields = ('file_size', 'mime_type', 'uploaded_at')

@admin.register(CfsmeStaticPage)
class CfsmeStaticPageAdmin(admin.ModelAdmin):
    list_display = ('title_id', 'page_type', 'status', 'created_at', 'updated_at')
    list_filter = ('page_type', 'status', 'category')
    search_fields = ('title_id', 'title_en', 'slug', 'content_id', 'content_en')
    prepopulated_fields = {'slug': ('title_id',)}
    filter_horizontal = ('tags',)
    readonly_fields = ('view_count', 'created_at', 'updated_at', 'published_at')

@admin.register(CfsmeDynamicPage)
class CfsmeDynamicPageAdmin(admin.ModelAdmin):
    list_display = ('title_id', 'content_type', 'status', 'view_count', 'created_at')
    list_filter = ('content_type', 'status', 'category')
    search_fields = ('title_id', 'title_en', 'slug', 'content_id', 'content_en', 'author_name')
    prepopulated_fields = {'slug': ('title_id',)}
    filter_horizontal = ('tags',)
    readonly_fields = ('view_count', 'download_count', 'created_at', 'updated_at', 'published_at')

@admin.register(CfsmeComment)
class CfsmeCommentAdmin(admin.ModelAdmin):
    list_display = ('author_name', 'author_email', 'content_type', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'is_spam', 'content_type', 'created_at')
    search_fields = ('author_name', 'author_email', 'content')
    readonly_fields = ('created_at', 'updated_at')

@admin.register(CfsmeSiteSettings)
class CfsmeSiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        # Hanya boleh satu settings
        return not CfsmeSiteSettings.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False