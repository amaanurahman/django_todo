from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('', views.todo_list_view, name='todo_list'),
    path('add/', views.add_todo_view, name='add_todo'),
    path('edit/<int:pk>/', views.edit_todo_view, name='edit_todo'),
    path('complete/<int:pk>/', views.complete_todo_view, name='complete_todo'),
    path('uncomplete/<int:pk>/', views.uncomplete_todo_view, name='uncomplete_todo'),
    path('delete/<int:pk>/', views.delete_todo_view, name='delete_todo'),
]
