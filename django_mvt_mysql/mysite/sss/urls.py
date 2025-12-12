from django.urls import path
from . import views

app_name = "sss"

urlpatterns = [
    path('', views.ItemListView.as_view(), name='list'),  # root of app shows item list
    path('add/', views.ItemCreateView.as_view(), name='create'),
    path('<int:pk>/', views.ItemDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.ItemUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', views.ItemDeleteView.as_view(), name='delete'),
]
