from django.conf import settings
from django.db import models
from django.utils import timezone
from django.db.models import F


class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    descricao = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nome


class Produto(models.Model):
    codigo = models.CharField(max_length=50, unique=True)
    descricao = models.CharField(max_length=255)
    quantidade = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, related_name='produtos')
    estoque_minimo = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    unidade = models.CharField(max_length=20, default='un')  # ex: un, kg, m, l
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.codigo} — {self.descricao}"

    @property
    def em_falta(self):
        return self.quantidade <= self.estoque_minimo


class Obra(models.Model):
    codigo = models.CharField(max_length=50, unique=True)
    nome = models.CharField(max_length=200)
    endereco = models.CharField(max_length=300, blank=True, null=True)
    responsavel = models.CharField(max_length=200, blank=True, null=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.codigo} - {self.nome}"


class Movimentacao(models.Model):
    TIPO_CHOICES = (
        ('ENTRADA', 'Entrada'),
        ('SAIDA', 'Saída'),
    )
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT, related_name='movimentacoes')
    obra = models.ForeignKey(Obra, on_delete=models.SET_NULL, blank=True, null=True, related_name='movimentacoes')
    tipo = models.CharField(max_length=10, choices=TIPO_CHOICES)
    quantidade = models.DecimalField(max_digits=12, decimal_places=2)
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    data = models.DateTimeField(default=timezone.now)
    observacao = models.TextField(blank=True, null=True)

    class Meta:
        ordering = ['-data']

    def __str__(self):
        return f"{self.tipo} {self.quantidade} de {self.produto} em {self.data:%Y-%m-%d}"

    def save(self, *args, **kwargs):
        is_new = self._state.adding
        previous = None
        if not is_new:
            try:
                previous = Movimentacao.objects.get(pk=self.pk)
            except Movimentacao.DoesNotExist:
                previous = None

        super().save(*args, **kwargs)

        if is_new:
            if self.tipo == 'ENTRADA':
                self.produto.quantidade = F('quantidade') + self.quantidade
            else:
                self.produto.quantidade = F('quantidade') - self.quantidade
            self.produto.save()
        else:
            if previous:
                if previous.tipo == 'ENTRADA':
                    self.produto.quantidade = F('quantidade') - previous.quantidade
                else:
                    self.produto.quantidade = F('quantidade') + previous.quantidade
                if self.tipo == 'ENTRADA':
                    self.produto.quantidade = F('quantidade') + self.quantidade
                else:
                    self.produto.quantidade = F('quantidade') - self.quantidade
                self.produto.save()
