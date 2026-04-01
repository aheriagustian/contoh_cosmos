from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_title = "COSMOS - Center For SME Movements"
admin.site.site_header = "Center For SME Movements"
admin.site.index_title = "COSMOS - Admin"

urlpatterns = [
    # Website Native (Root)
    path('', include('cfsme.urls')),
    
    # Admin Panel
    path('dapur/', admin.site.urls),
    
    # Editor
    path('ckeditor5/', include('django_ckeditor_5.urls')),
    
    # API App lainnya (Tetap dipertahankan dengan include, bukan definisi manual di sini)
    # Jika kamu benar-benar ingin menghapusnya nanti, tinggal comment saja.
    path('aktifit/', include('aktifit.urls')) if 'aktifit' in settings.INSTALLED_APPS else path('a/', include([])),
    path('ozatea/', include('ozatea.urls')) if 'ozatea' in settings.INSTALLED_APPS else path('o/', include([])),
    # ... dst
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
