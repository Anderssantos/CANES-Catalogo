
from django.db import models


class Produto(models.Model):
    nome = models.CharField(max_length=120)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    estoque = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.nome


class Pedido(models.Model):
    SITUACAO_CHOICES = [
        ("PENDENTE", "Pendente"),
        ("CONCLUIDO", "Concluído"),
    ]

    numero = models.CharField(max_length=20, unique=True)
    cliente = models.CharField(max_length=120)
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT)
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    quantidade = models.PositiveIntegerField(default=1)
    situacao = models.CharField(
        max_length=20,
        choices=SITUACAO_CHOICES,
        default="PENDENTE"
    )
    excluido_em = models.DateTimeField(
        null=True,
        blank=True,
        editable=False
    )

    def __str__(self):
        return f"Pedido {self.numero} - {self.cliente}"
