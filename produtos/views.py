from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DetailView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import F, Sum
from .models import Produto, Movimentacao, Obra
from .forms import ProdutoForm, MovimentacaoForm, ObraForm
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'produtos/dashboard.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['total_produtos'] = Produto.objects.count()
        ctx['produtos_falta'] = Produto.objects.filter(quantidade__lte=F('estoque_minimo')).count()
        ctx['ultimas_mov'] = Movimentacao.objects.select_related('produto', 'usuario')[:10]
        return ctx


class ProdutoListView(LoginRequiredMixin, ListView):
    model = Produto
    template_name = 'produtos/produto_list.html'
    paginate_by = 20


class ProdutoCreateView(LoginRequiredMixin, CreateView):
    model = Produto
    form_class = ProdutoForm
    template_name = 'produtos/produto_form.html'
    success_url = reverse_lazy('produtos:produto_list')


class ProdutoUpdateView(LoginRequiredMixin, UpdateView):
    model = Produto
    form_class = ProdutoForm
    template_name = 'produtos/produto_form.html'
    success_url = reverse_lazy('produtos:produto_list')


class ProdutoDetailView(LoginRequiredMixin, DetailView):
    model = Produto
    template_name = 'produtos/produto_detail.html'


class MovimentacaoListView(LoginRequiredMixin, ListView):
    model = Movimentacao
    template_name = 'produtos/movimentacao_list.html'
    paginate_by = 20


class MovimentacaoCreateView(LoginRequiredMixin, CreateView):
    model = Movimentacao
    form_class = MovimentacaoForm
    template_name = 'produtos/movimentacao_form.html'
    success_url = reverse_lazy('produtos:mov_list')

    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)


class ObraListView(LoginRequiredMixin, ListView):
    model = Obra
    template_name = 'produtos/obra_list.html'
    paginate_by = 20


class ObraCreateView(LoginRequiredMixin, CreateView):
    model = Obra
    form_class = ObraForm
    template_name = 'produtos/obra_form.html'
    success_url = reverse_lazy('produtos:obra_list')
