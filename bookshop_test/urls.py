from django.contrib import admin
from django.urls import path
from bookshop_ap.views import main_page, contacts_page, catalog_page

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', main_page),
    path('contacts/', contacts_page),
    path('catalog/', catalog_page)
]
