from django.urls import path
from . import views

app_name = 'mainnotes'

urlpatterns = [

    path('', views.folder_list, name='folder_list'),

    path('tree/', views.tree_view, name='tree_view'),

    path('folder/<int:folder_id>/', views.folder_list, name='folder_list'),
    path('folder/create/', views.folder_create, name='folder_create'),
    path('folder/create/<int:parent_id>/', views.folder_create, name='folder_create'),
    path('folder/delete/<int:folder_id>/', views.folder_delete, name='folder_delete'),

    path('notes/', views.note_list, name='note_list'),
    path('note/<int:note_id>/', views.note_detail, name='note_detail'),
    path('note/create/', views.note_create, name='note_create'),
    path('note/create/<int:folder_id>/', views.note_create, name='note_create'),
    path('note/edit/<int:note_id>/', views.note_edit, name='note_edit'),
    path('note/delete/<int:note_id>/', views.note_delete, name='note_delete'),

    path('register/', views.register, name='register'),
]