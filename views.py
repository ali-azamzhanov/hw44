from django.shortcuts import render
from .forms import ContactForm
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView
from .models import Post
from .forms import PostForm

def contact_view(request):
    message = None
    name = None
    form = ContactForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        name = form.cleaned_data["name"]
        message = f"Спасибо, {name}!"
    return render(request, "contact.html", {"form": form, "message": message})


class PostListView(ListView):
    model = Post
    template_name = "post_list.html"
    context_object_name = "posts"


class PostCreateView(CreateView):
    model = Post
    form_class = PostForm
    template_name = "post_form.html"
    success_url = reverse_lazy('post_list')

class PostUpdateView(UpdateView):
    model = Post
    form_class = PostForm
    template_name = "post_form.html"
    success_url = reverse_lazy('post_list')

# Create your views here.
