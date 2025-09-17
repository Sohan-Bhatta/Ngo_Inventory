from django.urls import path
from . import views
urlpatterns = [
    path('home/', views.home_page, name="home_page"),
    path('donor/', views.donor_page, name="donor_page"),
    path('voluntree/', views.voluntree_page, name="voluntree_page"),
    path('', views.index_page, name="index_page"),
]


