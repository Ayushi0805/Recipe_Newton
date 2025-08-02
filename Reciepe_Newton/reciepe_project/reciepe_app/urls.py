from django.contrib import admin
from django.urls import path
from . import views

from django.conf import settings
from django.conf.urls.static import static
from django.contrib.staticfiles.urls import staticfiles_urlpatterns

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('reciepe/', views.reciepe, name='reciepe'),
    path('delete_reciepe/<id>/', views.delete_reciepe, name="delete_recipe"),
    path('update_reciepe/<id>/', views.update_reciepe, name="update_recipe"),
    path('login_page/', views.login_page, name='login_page'),
    path('logout_page', views.logout_page, name='logout_page'),
    path('register/', views.register, name='register'),
    

]


if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root= settings.MEDIA_ROOT)


urlpatterns += staticfiles_urlpatterns()