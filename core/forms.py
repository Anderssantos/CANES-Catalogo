
from django import forms
from .models import Produto, Pedido


class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ["nome", "preco", "estoque"]


class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = [
            "numero",
            "cliente",
            "produto",
            "preco_unitario",
            "quantidade",
            "situacao"
        ]
