# models.py (untuk CF SME - tambahkan di file yang sama)
import uuid
from django.db import models
from django.utils.translation import gettext_lazy as _
import random
from django.utils import timezone

# Helper Functions untuk CF SME
def IntDefaultSME():
    """Generate a random 8-digit ID untuk CF SME"""
    return ''.join([str(random.randint(0, 9)) for _ in range(8)])

def media_path(instance, filename):
    """Custom file upload path untuk CF SME"""
    now = timezone.now()
    return f"cfsme/media/{now.year}/{now.month}/{filename}"

# ==================== USER MODEL (Super Simple) ====================
class CfsmeUser(models.Model):
    id = models.CharField(primary_key=True, max_length=20, default=IntDefaultSME, editable=True)
    username = models.CharField(_('Username'), max_length=100, unique=True, default="admin")
    password = models.CharField(_('Password'), max_length=100, default="admin123")
    full_name = models.CharField(_('Full Name'), max_length=200, default="Administrator")
    email = models.EmailField(_('Email'), blank=True, null=True)
    
    # Status
    is_active = models.BooleanField(default=True)
    last_login = models.DateTimeField(null=True, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.username}"
    
    def check_password(self, raw_password):
        """Cek password sederhana - langsung compare string"""
        return self.password == raw_password

# ==================== CATEGORY MODEL ====================
class CfsmeCategory(models.Model):
    id = models.CharField(primary_key=True, max_length=20, default=IntDefaultSME, editable=True)
    name_id = models.CharField(_('Nama ID'), max_length=200)
    name_en = models.CharField(_('Nama EN'), max_length=200)
    slug = models.SlugField(_('Slug'), max_length=200, unique=True)
    description_id = models.TextField(_('Deskripsi ID'), blank=True, null=True)
    description_en = models.TextField(_('Deskripsi EN'), blank=True, null=True)
    
    # Hierarchy
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, 
                              related_name='children')
    order = models.IntegerField(_('Order'), default=0)
    
    # Status
    is_active = models.BooleanField(_('Aktif'), default=True)
    show_in_menu = models.BooleanField(_('Tampil di Menu'), default=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'name_id']
        verbose_name_plural = "Categories"
    
    def __str__(self):
        return f"{self.name_id}"

# ==================== TAG MODEL ====================
class CfsmeTag(models.Model):
    id = models.CharField(primary_key=True, max_length=20, default=IntDefaultSME, editable=True)
    name_id = models.CharField(_('Nama ID'), max_length=100)
    name_en = models.CharField(_('Nama EN'), max_length=100)
    slug = models.SlugField(_('Slug'), max_length=100, unique=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name_id}"

# ==================== MEDIA MODEL ====================
class CfsmeMedia(models.Model):
    FILE_TYPE_CHOICES = [
        ('image', 'Image'),
        ('document', 'Document'),
        ('video', 'Video'),
        ('audio', 'Audio'),
        ('other', 'Other'),
    ]
    
    id = models.CharField(primary_key=True, max_length=20, default=IntDefaultSME, editable=True)
    file = models.FileField(_('File'), upload_to=media_path)
    file_name = models.CharField(_('Nama File'), max_length=500)
    file_type = models.CharField(_('Tipe File'), max_length=50, choices=FILE_TYPE_CHOICES)
    file_size = models.IntegerField(_('Ukuran File'))  # in bytes
    mime_type = models.CharField(_('MIME Type'), max_length=100)
    
    # For images
    width = models.IntegerField(_('Width'), null=True, blank=True)
    height = models.IntegerField(_('Height'), null=True, blank=True)
    alt_text = models.CharField(_('Alt Text'), max_length=500, blank=True, null=True)
    
    # Status
    is_public = models.BooleanField(_('Public'), default=True)
    
    # Timestamps
    uploaded_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.file_name}"

# ==================== STATIC PAGE MODEL ====================
class CfsmeStaticPage(models.Model):
    PAGE_TYPE_CHOICES = [
        ('aplikasi_digital', 'Aplikasi Digital'),
        ('research_highlight', 'Research Highlight'),
        ('agenda', 'Agenda'),
        ('laporan_tahunan', 'Laporan Tahunan'),
        ('about', 'Tentang Kami'),
        ('contact', 'Kontak'),
        ('custom', 'Custom'),
    ]
    
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]
    
    id = models.CharField(primary_key=True, max_length=20, default=IntDefaultSME, editable=True)
    
    # Content - Indonesian
    title_id = models.CharField(_('Judul ID'), max_length=500)
    slug = models.SlugField(_('Slug'), max_length=500, unique=True)
    content_id = models.TextField(_('Konten ID'))
    excerpt_id = models.TextField(_('Excerpt ID'), blank=True, null=True)
    
    # Content - English
    title_en = models.CharField(_('Judul EN'), max_length=500, blank=True, null=True)
    content_en = models.TextField(_('Konten EN'), blank=True, null=True)
    excerpt_en = models.TextField(_('Excerpt EN'), blank=True, null=True)
    
    # Page Info
    page_type = models.CharField(_('Tipe Halaman'), max_length=50, choices=PAGE_TYPE_CHOICES)
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='draft')
    
    # Media
    featured_image = models.ForeignKey(CfsmeMedia, on_delete=models.SET_NULL, 
                                      null=True, blank=True, related_name='static_featured')
    
    # Categorization
    category = models.ForeignKey(CfsmeCategory, on_delete=models.SET_NULL, 
                                null=True, blank=True, related_name='static_pages')
    tags = models.ManyToManyField(CfsmeTag, blank=True, related_name='static_pages')
    
    # SEO
    meta_title_id = models.CharField(_('Meta Title ID'), max_length=500, blank=True, null=True)
    meta_description_id = models.TextField(_('Meta Description ID'), blank=True, null=True)
    meta_keywords_id = models.CharField(_('Meta Keywords ID'), max_length=500, blank=True, null=True)
    
    meta_title_en = models.CharField(_('Meta Title EN'), max_length=500, blank=True, null=True)
    meta_description_en = models.TextField(_('Meta Description EN'), blank=True, null=True)
    meta_keywords_en = models.CharField(_('Meta Keywords EN'), max_length=500, blank=True, null=True)
    
    # Settings
    is_featured = models.BooleanField(_('Featured'), default=False)
    allow_comments = models.BooleanField(_('Allow Comments'), default=False)
    view_count = models.IntegerField(_('View Count'), default=0)
    
    # Ordering
    menu_order = models.IntegerField(_('Menu Order'), default=0)
    show_in_menu = models.BooleanField(_('Show in Menu'), default=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(_('Published At'), null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title_id}"

# ==================== DYNAMIC PAGE MODEL ====================
class CfsmeDynamicPage(models.Model):
    CONTENT_TYPE_CHOICES = [
        ('buku_saku', 'Buku Saku'),
        ('full_text_report', 'Full-text Report'),
        ('policy_brief', 'Policy Brief'),
        ('opini', 'Opini'),
        ('riset_artikel', 'Riset Artikel'),
        ('knowledge_base', 'Knowledge Base'),
        ('berita', 'Berita'),
        ('artikel', 'Artikel'),
    ]
    
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]
    
    id = models.CharField(primary_key=True, max_length=20, default=IntDefaultSME, editable=True)
    
    # Content - Indonesian
    title_id = models.CharField(_('Judul ID'), max_length=500)
    slug = models.SlugField(_('Slug'), max_length=500, unique=True)
    content_id = models.TextField(_('Konten ID'))
    excerpt_id = models.TextField(_('Excerpt ID'), blank=True, null=True)
    
    # Content - English
    title_en = models.CharField(_('Judul EN'), max_length=500, blank=True, null=True)
    content_en = models.TextField(_('Konten EN'), blank=True, null=True)
    excerpt_en = models.TextField(_('Excerpt EN'), blank=True, null=True)
    
    # Content Info
    content_type = models.CharField(_('Tipe Konten'), max_length=50, choices=CONTENT_TYPE_CHOICES)
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='draft')
    
    # Author Info
    author_name = models.CharField(_('Nama Penulis'), max_length=200, blank=True, null=True)
    author_title = models.CharField(_('Jabatan Penulis'), max_length=200, blank=True, null=True)
    author_photo = models.ForeignKey(CfsmeMedia, on_delete=models.SET_NULL, 
                                    null=True, blank=True, related_name='authored_by')
    
    # Media
    featured_image = models.ForeignKey(CfsmeMedia, on_delete=models.SET_NULL, 
                                      null=True, blank=True, related_name='dynamic_featured')
    
    # Categorization
    category = models.ForeignKey(CfsmeCategory, on_delete=models.SET_NULL, 
                                null=True, blank=True, related_name='dynamic_pages')
    tags = models.ManyToManyField(CfsmeTag, blank=True, related_name='dynamic_pages')
    
    # Stats
    view_count = models.IntegerField(_('View Count'), default=0)
    read_time = models.IntegerField(_('Read Time (minutes)'), default=5)
    download_count = models.IntegerField(_('Download Count'), default=0)
    
    # Publication
    publication_date = models.DateField(_('Tanggal Publikasi'), null=True, blank=True)
    publisher = models.CharField(_('Penerbit'), max_length=200, blank=True, null=True)
    isbn = models.CharField(_('ISBN'), max_length=50, blank=True, null=True)
    
    # SEO
    meta_title_id = models.CharField(_('Meta Title ID'), max_length=500, blank=True, null=True)
    meta_description_id = models.TextField(_('Meta Description ID'), blank=True, null=True)
    meta_keywords_id = models.CharField(_('Meta Keywords ID'), max_length=500, blank=True, null=True)
    
    meta_title_en = models.CharField(_('Meta Title EN'), max_length=500, blank=True, null=True)
    meta_description_en = models.TextField(_('Meta Description EN'), blank=True, null=True)
    meta_keywords_en = models.CharField(_('Meta Keywords EN'), max_length=500, blank=True, null=True)
    
    # Settings
    is_featured = models.BooleanField(_('Featured'), default=False)
    allow_comments = models.BooleanField(_('Allow Comments'), default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(_('Published At'), null=True, blank=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.title_id}"
    
    def increment_view(self):
        """Increment view count"""
        self.view_count += 1
        self.save()

# ==================== COMMENT MODEL ====================
class CfsmeComment(models.Model):
    id = models.CharField(primary_key=True, max_length=20, default=IntDefaultSME, editable=True)
    
    # Comment content
    author_name = models.CharField(_('Nama'), max_length=200)
    author_email = models.EmailField(_('Email'))
    author_website = models.URLField(_('Website'), blank=True, null=True)
    content = models.TextField(_('Komentar'))
    
    # Reference to content
    content_type = models.CharField(_('Tipe Konten'), max_length=20, 
                                   choices=[('static', 'Static'), ('dynamic', 'Dynamic')])
    content_id = models.CharField(_('ID Konten'), max_length=20)  # ID dari StaticPage atau DynamicPage
    
    # Status
    is_approved = models.BooleanField(_('Disetujui'), default=False)
    is_spam = models.BooleanField(_('Spam'), default=False)
    
    # Hierarchy
    parent = models.ForeignKey('self', on_delete=models.CASCADE, 
                              null=True, blank=True, related_name='replies')
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Komentar oleh {self.author_name}"

# ==================== SITE SETTINGS MODEL ====================
class CfsmeSiteSettings(models.Model):
    id = models.CharField(primary_key=True, max_length=20, default=IntDefaultSME, editable=True)
    
    # Basic Info
    site_name_id = models.CharField(_('Nama Situs ID'), max_length=200, default="Center for SME")
    site_name_en = models.CharField(_('Nama Situs EN'), max_length=200, default="Center for SME")
    site_description_id = models.TextField(_('Deskripsi Situs ID'), blank=True, null=True)
    site_description_en = models.TextField(_('Deskripsi Situs EN'), blank=True, null=True)
    
    # Contact Info
    contact_email = models.EmailField(_('Email Kontak'), default="info@centerforsme.org")
    contact_phone = models.CharField(_('Telepon Kontak'), max_length=50, blank=True, null=True)
    contact_address_id = models.TextField(_('Alamat ID'), blank=True, null=True)
    contact_address_en = models.TextField(_('Alamat EN'), blank=True, null=True)
    
    # Social Media
    facebook_url = models.URLField(_('Facebook URL'), blank=True, null=True)
    twitter_url = models.URLField(_('Twitter URL'), blank=True, null=True)
    instagram_url = models.URLField(_('Instagram URL'), blank=True, null=True)
    linkedin_url = models.URLField(_('LinkedIn URL'), blank=True, null=True)
    youtube_url = models.URLField(_('YouTube URL'), blank=True, null=True)
    
    # Media
    logo = models.ForeignKey(CfsmeMedia, on_delete=models.SET_NULL, 
                            null=True, blank=True, related_name='site_logo')
    favicon = models.ForeignKey(CfsmeMedia, on_delete=models.SET_NULL, 
                               null=True, blank=True, related_name='site_favicon')
    
    # Settings
    default_language = models.CharField(_('Bahasa Default'), max_length=10, 
                                       choices=[('id', 'Indonesia'), ('en', 'English')], 
                                       default='id')
    enable_comments = models.BooleanField(_('Aktifkan Komentar'), default=True)
    
    # Timestamps
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        # Hanya satu settings yang diperbolehkan
        self.__class__.objects.exclude(id=self.id).delete()
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Site Settings"