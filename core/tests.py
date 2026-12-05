
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from .models import Pedido, Produto


class TestesCANES(TestCase):

    def setUp(self):
        self.produto = Produto.objects.create(
            nome="Teclado",
            preco=Decimal("89.90"),
            estoque=5
        )

    def test_cadastro_produto(self):
        self.assertEqual(Produto.objects.count(), 1)

    def test_valor_estoque(self):
        valor = self.produto.preco * self.produto.estoque
        self.assertEqual(valor, Decimal("449.50"))

    def test_pagina_catalogo(self):
        resposta = self.client.get(reverse("catalogo"))
        self.assertEqual(resposta.status_code, 200)

    def test_cadastro_pedido(self):
        pedido = Pedido.objects.create(
            numero="CAN-001",
            cliente="Ana Silva",
            produto=self.produto,
            preco_unitario=Decimal("89.90"),
            quantidade=2,
            situacao="PENDENTE"
        )

        self.assertEqual(Pedido.objects.count(), 1)
        self.assertEqual(pedido.quantidade, 2)

    def test_exclusao_logica_pedido(self):
        pedido = Pedido.objects.create(
            numero="CAN-002",
            cliente="Bruno Santos",
            produto=self.produto,
            preco_unitario=Decimal("89.90"),
            quantidade=1,
            situacao="PENDENTE"
        )

        resposta = self.client.post(
            reverse("excluir_pedido", args=[pedido.id])
        )

        pedido.refresh_from_db()

        self.assertEqual(resposta.status_code, 302)
        self.assertIsNotNone(pedido.excluido_em)
