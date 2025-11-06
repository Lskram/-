from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView, TemplateView

urlpatterns = [
    path('', RedirectView.as_view(url='/restaurantly/', permanent=False), name='home'),
    path('admin/', admin.site.urls),
    path('restaurantly/', TemplateView.as_view(template_name='restaurantly/pages/index.html'), name='restaurantly'),
    path('restaurantly/starter-page.html', TemplateView.as_view(template_name='restaurantly/pages/starter-page.html'), name='restaurantly-starter'),
]
