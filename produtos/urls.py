from django.urls import path
from . import views

app_name = 'produtos'

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),

    path('produtos/', views.ProdutoListView.as_view(), name='produto_list'),
    path('produtos/novo/', views.ProdutoCreateView.as_view(), name='produto_create'),
    path('produtos/<int:pk>/editar/', views.ProdutoUpdateView.as_view(), name='produto_edit'),
    path('produtos/<int:pk>/', views.ProdutoDetailView.as_view(), name='produto_detail'),

    path('movimentacoes/', views.MovimentacaoListView.as_view(), name='mov_list'),
    path('movimentacoes/nova/', views.MovimentacaoCreateView.as_view(), name='mov_create'),

    path('obras/', views.ObraListView.as_view(), name='obra_list'),
    path('obras/nova/', views.ObraCreateView.as_view(), name='obra_create'),
]
