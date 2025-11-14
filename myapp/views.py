from django.shortcuts import render

def index(request):
    return render(request, 'myapp/home.html')


# Create your views here.

from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from .models import Item

class ItemCreateView(CreateView):
    model = Item
    fields = ['name', 'description', 'price']
    template_name = 'myapp/item_form.html'  # Optional: customize the form template
    success_url = reverse_lazy('item-list')  # Redirect to item list after successful creation

class ItemListView(ListView):
    model = Item
    template_name = 'myapp/item_list.html'
    context_object_name = 'items'

class ItemDetailView(DetailView):
    model = Item
    template_name = 'myapp/item_detail.html'
    context_object_name = 'item'

class ItemUpdateView(UpdateView):
    model = Item
    fields = ['name', 'description', 'price']
    template_name = 'myapp/item_form.html'  # Optional: customize the form template
    success_url = reverse_lazy('item-list')

class ItemDeleteView(DeleteView):
    model = Item
    template_name = 'myapp/item_confirm_delete.html'
    success_url = reverse_lazy('item-list')

    from django.shortcuts import render

    def index(request):
        return render(request, 'myapp/home.html')

