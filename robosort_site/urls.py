from django.urls import path
from core import views
from django.contrib import admin


urlpatterns = [
    path('admin/', admin.site.urls),  # 👈 Бұл жол міндетті!
    path('', views.index_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('account/', views.account_view, name='account'),
    path('how-it-works/', views.how_it_works_view, name='how_it_works_page'),
    path('applications/', views.applications_view, name='applications'),
    path('contact/', views.contact_view, name='contact'),
    path('gallery/', views.gallery_view, name='gallery'),
    path('register/', views.register_view, name='register'),

]



