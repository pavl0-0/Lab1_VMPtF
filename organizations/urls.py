from django.urls import path
from . import views

urlpatterns = [
    path('', views.organization_list, name='organization_list'),
    path('campaigns/', views.campaign_list, name='all_campaigns'), 
    
    path('campaign/new/', views.campaign_create, name='campaign_create'),
    path('campaign/<int:pk>/edit/', views.campaign_update, name='campaign_update'),
    path('campaign/<int:pk>/delete/', views.campaign_delete, name='campaign_delete'),
    path('organization/<int:pk>/dashboard/', views.organization_dashboard, name='org_dashboard'),
]