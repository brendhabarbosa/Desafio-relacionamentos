
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Livro, Autor
from .forms import AutorModelForm, LivroModelForm
from django.urls import reverse_lazy, reverse
class BookView(LoginRequiredMixin, ListView):
    model = Livro
    template_name = "biblioteca/listar_livros.html"
    context_object_name = "livros"
    queryset = Livro.objects.order_by("titulo")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["total_livros"] = Livro.objects.count()
        context["livros_disponiveis"] = Livro.objects.filter(
            disponivel=True
        ).count()

        return context

class AutorDetailView(LoginRequiredMixin, DetailView):
    model = Autor
    template_name = "biblioteca/author_detail.html"

class CreateAutorView(LoginRequiredMixin, CreateView):
    model = Autor
    form_class = AutorModelForm
    template_name = "biblioteca/author_cadastro.html"
    def get_success_url(self):
        return reverse(
            "biblioteca:author_detail",
            kwargs={"pk": self.object.pk}
        )

class CreateLivroView(LoginRequiredMixin, CreateView):
    model = Livro
    form_class = LivroModelForm
    template_name = "biblioteca/livro_form.html"
    success_url = reverse_lazy("biblioteca:listar_livros")

    def form_valid(self, form):
        form.instance.registered_by = self.request.user
        return super().form_valid(form)

class UpdateLivroView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Livro
    form_class = LivroModelForm
    template_name = "biblioteca/livro_form.html"
    success_url = reverse_lazy("biblioteca:listar_livros")

    def test_func(self):
        livro = self.get_object()
        return livro.registered_by == self.request.user

class DeleteLivroView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Livro
    template_name = "biblioteca/livro_confirm_delete.html"
    success_url = reverse_lazy("biblioteca:listar_livros")

    def test_func(self):
        livro = self.get_object()
        return livro.registered_by == self.request.user

class SobreView(TemplateView, LoginRequiredMixin):
    template_name = "biblioteca/sobre.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["total_livros"] = Livro.objects.count()
        context["livros_disponiveis"] = Livro.objects.filter(
            disponivel=True
        ).count()

        return context