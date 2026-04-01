from django.shortcuts import render, get_object_or_404
from .models import CfsmeStaticPage, CfsmeDynamicPage, CfsmeCategory, CfsmeSiteSettings

def index(request):
    """Halaman Beranda"""
    # Ambil publikasi terbaru (DynamicPage dengan status published)
    recent_publications = CfsmeDynamicPage.objects.filter(status='published').order_by('-created_at')[:3]
    
    # Ambil settings situs
    settings = CfsmeSiteSettings.objects.first()
    
    context = {
        'recent_publications': recent_publications,
        'settings': settings,
    }
    return render(request, 'cfsme/index.html', context)

def static_page(request, slug):
    """Halaman Statis (Tentang Kami, Kontak, dll)"""
    page = get_object_or_404(CfsmeStaticPage, slug=slug, status='published')
    
    # Increment view count
    page.view_count += 1
    page.save()
    
    context = {
        'page': page,
    }
    return render(request, 'cfsme/page_detail.html', context)

def publication_list(request):
    """Daftar Publikasi/Berita"""
    publications = CfsmeDynamicPage.objects.filter(status='published').order_by('-created_at')
    
    # Filter by category if provided
    category_slug = request.GET.get('category')
    if category_slug:
        category = get_object_or_404(CfsmeCategory, slug=category_slug)
        publications = publications.filter(category=category)
    
    context = {
        'publications': publications,
    }
    return render(request, 'cfsme/publication_list.html', context)

def publication_detail(request, slug):
    """Detail Publikasi"""
    publication = get_object_or_404(CfsmeDynamicPage, slug=slug, status='published')
    
    # Increment view count
    publication.increment_view()
    
    # Ambil publikasi terkait (kategori sama)
    related = CfsmeDynamicPage.objects.filter(
        status='published', 
        category=publication.category
    ).exclude(id=publication.id)[:3]
    
    context = {
        'publication': publication,
        'related': related,
    }
    return render(request, 'cfsme/publication_detail.html', context)
