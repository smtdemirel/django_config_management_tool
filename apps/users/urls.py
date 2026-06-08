from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('', views.UserRecordListView.as_view(), name='list'),
    path('create/', views.UserRecordCreateView.as_view(), name='create'),
    path('search/', views.UserRecordSearchView.as_view(), name='search'),
    path('<int:pk>/', views.UserRecordDetailView.as_view(), name='detail'),
]
