from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Post
from .forms import PostForm
from django.db import models
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField

def home(request):
    return render(request, 'core/home.html')

def about(request):
    return render(request, 'core/about.html')

class PostListView(ListView):
    model = Post
    template_name = 'core/pages.html'
    context_object_name = 'posts'

class Perfil(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.username

from django.shortcuts import get_object_or_404, redirect
from .models import Post, Comentario

class PostDetailView(DetailView):
    model = Post
    template_name = 'core/page_detail.html'

    def post(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')

        post = self.get_object()
        contenido = request.POST.get('contenido')

        if contenido:
            Comentario.objects.create(
                post=post,
                autor=request.user,
                contenido=contenido
            )

        return redirect('page_detail', pk=post.pk)

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'core/page_form.html'
    success_url = reverse_lazy('pages')

    def form_valid(self, form):
        form.instance.autor = self.request.user
        return super().form_valid(form)
# Create your views here.

from django.views.generic import DeleteView

class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'core/page_confirm_delete.html'
    success_url = reverse_lazy('pages')
    
    
def buscar(request):
    query = request.GET.get("q")

    resultados = []

    if query:
        resultados = Post.objects.filter(titulo__icontains=query)

    return render(request, "core/buscar.html", {"resultados": resultados})

from django.contrib.auth.forms import UserCreationForm
from django.views.generic import CreateView

class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('login')