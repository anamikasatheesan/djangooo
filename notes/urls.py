from django.urls import path
from . import views
from django.contrib.auth import views as auth_views  
urlpatterns = [
    path('', views.notes_list, name='notes_list'),
    path('add/', views.add_note, name='add_note'),
    path('edit/<int:id>/',views.edit_note,name='edit_note'),
    path('delate/<int:id>/',views.delete_note,name='delete_note'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'), 
]

