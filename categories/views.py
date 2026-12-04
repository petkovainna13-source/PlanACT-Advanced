from django.contrib import messages
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.db.models import ProtectedError
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from categories.models import Category

# Create your views here.
class CategoryView(ListView):
    model=Category
    template_name='categories/category_list.html'

class CategoryCreateView(PermissionRequiredMixin,CreateView):
    permission_required = 'categories.add_category'
    model=Category
    template_name='categories/category_create.html'
    fields=['name','description']
    success_url=reverse_lazy('category_list')

class CategoryEditView(PermissionRequiredMixin,UpdateView):
    permission_required ='categories.change_category'
    model=Category
    template_name='categories/category_edit.html'
    fields=['name','description']
    success_url=reverse_lazy('category_list')

class CategoryDeleteView(PermissionRequiredMixin,DeleteView):
    permission_required ='categories.delete_category'
    model=Category
    template_name = 'categories/category_delete.html'
    success_url=reverse_lazy('category_list')

    def form_valid(self,form):
        try:
            return super().form_valid(form)
        except ProtectedError:
            messages.error(self.request,'You cannot delete this category '
                                        'while it belongs to existing activities')
            return redirect('category_list')