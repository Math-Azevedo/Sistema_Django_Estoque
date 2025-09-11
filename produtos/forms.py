from django import forms
from .models import Produto, Movimentacao, Obra


class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ['codigo', 'descricao', 'categoria', 'quantidade', 'estoque_minimo', 'unidade']


class MovimentacaoForm(forms.ModelForm):
    class Meta:
        model = Movimentacao
        fields = ['produto', 'obra', 'tipo', 'quantidade', 'observacao']

    def clean(self):
        cleaned = super().clean()
        tipo = cleaned.get('tipo')
        qtd = cleaned.get('quantidade')
        produto = cleaned.get('produto')
        if tipo == 'SAIDA' and produto and qtd:
            if produto.quantidade < qtd:
                raise forms.ValidationError("Quantidade insuficiente em estoque para esta saída.")
        return cleaned


class ObraForm(forms.ModelForm):
    class Meta:
        model = Obra
        fields = ['codigo', 'nome', 'endereco', 'responsavel']
