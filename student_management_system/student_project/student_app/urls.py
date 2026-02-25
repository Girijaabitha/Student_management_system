from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='homeurl'),
    path('view/',views.view_page,name='viewurl'),
    path('add/',views.add_page,name='addurl')
]
