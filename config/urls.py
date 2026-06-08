from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

admin.site.site_header = 'Kampanya Yönetim Sistemi - Admin'
admin.site.site_title = 'KYS Admin'
admin.site.index_title = 'Yönetim Paneli'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('apps.accounts.urls', namespace='accounts')),
    path('dashboard/', include('apps.dashboard.urls', namespace='dashboard')),
    path('campaigns/', include('apps.campaigns.urls', namespace='campaigns')),
    path('users/', include('apps.users.urls', namespace='users')),
    path('audit/', include('apps.audit.urls', namespace='audit')),
    path('', RedirectView.as_view(url='/dashboard/', permanent=False)),
]
