from django.urls import path
from .views import  ItemCreateView, ItemListView, ItemDetailView, ItemUpdateView, ItemDeleteView

urlpatterns = [
    path('item/create/', ItemCreateView.as_view(), name='item-create'),
    path('item/', ItemListView.as_view(), name='item-list'),
    path('item/<int:pk>/', ItemDetailView.as_view(), name='item-detail'),
    path('item/<int:pk>/update/', ItemUpdateView.as_view(), name='item-update'),
    path('item/<int:pk>/delete/', ItemDeleteView.as_view(), name='item-delete'),
]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
]

