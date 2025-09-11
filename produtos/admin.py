from django.contrib import admin
from .models import Categoria, Produto, Obra, Movimentacao


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nome', 'descricao')


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'descricao', 'categoria', 'quantidade', 'estoque_minimo', 'unidade')
    search_fields = ('codigo', 'descricao')
    list_filter = ('categoria',)


@admin.register(Obra)
class ObraAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nome', 'responsavel', 'criado_em')
    search_fields = ('codigo', 'nome', 'responsavel')


@admin.register(Movimentacao)
class MovimentacaoAdmin(admin.ModelAdmin):
    list_display = ('produto', 'tipo', 'quantidade', 'obra', 'usuario', 'data')
    list_filter = ('tipo', 'data', 'obra')
    search_fields = ('produto__codigo', 'produto__descricao')
