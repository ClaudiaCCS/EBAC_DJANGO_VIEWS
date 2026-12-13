from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponseRedirect
from django.views.generic import (
    ListView, 
    DetailView, 
    RedirectView,
    CreateView,
    UpdateView,
    DeleteView
)
from django.shortcuts import render, get_object_or_404

from .forms import ProductModelForm
from .mixins import TemplateTitleMixin
from .models import Product, DigitalProduct

class ProtectedListView(TemplateTitleMixin, LoginRequiredMixin, ListView):
    model = Product
    template_name = "products/product_list.html"
    title = "Productos Protegidos"

    def get_queyset(self):
        return Product.objects.filter(user = self.request.user)
    

class ProtectedProductUpdateView(LoginRequiredMixin, UpdateView):
    form_class = ProductModelForm
    template_name = "products/product_detail.html"

    def get_queryset(self):
        return Product.objects.filter(user = self.request.user)

    def get_success_url(self):
        return self.object.get_edit_url()


class ProtectedProductDeleteView(LoginRequiredMixin, DeleteView):
    template_name = "forms-delete.html"

    def get_queryset(self):
        return Product.objects.filter(user = self.request.user)

    def get_success_url(self):
        return "/products/products"

class ProtectedProductCreateView(LoginRequiredMixin, CreateView):
    form_class = ProductModelForm
    template_name = "forms.html"

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def form_invalid(self, form):
        return super().form_invalid(form)

class ProductIDRedirectView(RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        url_params = self.kwargs
        pk = url_params.get("pk")
        obj = get_object_or_404(Product, pk = pk)
        slug = obj.slug
        return f"/products/products/{slug}"

class ProductRedirectView(RedirectView):
    def get_redirect_url(self, *args, **kwargs):
        url_params = self.kwargs
        slug = url_params.get("slug")
        return f"/products/products/{slug}"

class DigitalProductListView(TemplateTitleMixin, ListView):
    model = DigitalProduct
    template_name = "products/product_list.html"
    title = "Productos Digitales"

    
class ProductListView(TemplateTitleMixin, ListView):
    # Todo esto es lo que pasa internamente al llamarlo del model:
    # app_label = "produts"
    # model = Product
    # view_name = list
    # template_name = <app_name>/<model>_<view_name>.html
    # template_name = products/product_list.html
    model = Product
    title = "Productos Físicos"

class ProductDetailView(DetailView):
    model = Product

class ProtectedProductDetailView(LoginRequiredMixin, DetailView):
    model = Product







# Todo esto fué para comprender, con fines educativos
# Vista basada en funciones
# def about_us_redirect_view(request):
#     return HttpResponseRedirect("/about/")

# # Vista basada en clases
# class AboutUsRedirectView(RedirectView):
#      url = "/products/about/"

# Pero se va a realizar en URLS.PY





# from django.decorators.http import require_http_methods

#from .models import Product, Post, User

# def about_us_view(request):
#     return render(request, "about.html", {})

# class AboutUsView(View):
#     def get(self, request):
#         return render(request, "about.html", {})

# class AboutUsView(TemplateView):
#     template_name = "about.html"









# Create your views here.
# Todo esto se había escrito de forma teórica para explicar como funcionan las vistas con clases

# def product_list_view(request):
#     if request.method == "POST":
#         print(request.POST)
#     print(request.method == "POST")
#     return render(request, "template", {})

# class ProductHomeView(View):
#     def get(self, *args, **kwargs):
#         return render(request, "template", {})

#     def post(self, *args, **kwargs):
#         print(request.POST, "template", {})
#         return render(request, "template", {})


# class ProductListView(ListView):
#     queryset = Product.objects.all()

# product_list_view = ProductListView.as_view()

# class BlogPostsListView(ListView):
#     queryset = Post.objects.all()

# class BlogPostsListView(ListView):
#     queryset = User.objects.all()