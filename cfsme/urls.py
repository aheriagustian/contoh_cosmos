from django.urls import path
from . import views

app_name = 'cfsme'

urlpatterns = [
    path('', views.index, name='index'),
    path('publications/', views.publication_list, name='publication_list'),
    path('publication/<slug:slug>/', views.publication_detail, name='publication_detail'),
    path('<slug:slug>/', views.static_page, name='static_page'),
]
