from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('blog/', views.blog_list, name='blog-list'), 
    path('blog/<int:blog_id>', views.get_sinlgleNewsPage, name='blog-detail'),  
]
