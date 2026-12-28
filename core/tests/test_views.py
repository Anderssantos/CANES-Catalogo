from types import SimpleNamespace

from django.test import RequestFactory, SimpleTestCase
from django.urls import resolve, reverse

from core import views


class ViewsGeraisTests(SimpleTestCase):
    def test_inicio_exibe_apresentacao_e_navegacao(self):
        response = self.client.get(reverse("inicio"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "core/index.html")
        self.assertContains(response, "CANES | Início")
        self.assertContains(response, "Bem-vindo ao catálogo CANES!")

        for nome in ("inicio", "vitrine", "login", "signup"):
            with self.subTest(nome=nome):
                self.assertContains(response, f'href="{reverse(nome)}"')

        response = self.client.get(reverse("saudacao", args=["Maria"]))
        self.assertTemplateUsed(response, "core/saudacao.html")
        self.assertEqual(response.context["nome"], "Maria")
        self.assertContains(response, "Maria")

        response = self.client.get(reverse("sobre"))
        self.assertContains(response, "CANES é um projeto de catálogo web.")

    def test_rotas_nomeadas_resolvem_views_e_identificadores_corretos(self):
        nomes = (
            "inicio", "catalogo", "pedidos", "cadastrar_categoria",
            "cadastrar_produto", "cadastrar_pedido",
            "editar_produto", "excluir_produto",
            "editar_pedido", "excluir_pedido",
        )

        for nome in nomes:
            with self.subTest(nome=nome):
                args = [42] if nome.startswith(("editar_", "excluir_")) else []
                rota = resolve(reverse(nome, args=args))

                self.assertEqual(rota.func, getattr(views, nome))
                self.assertEqual(list(rota.kwargs.values()), args)

    def test_pagina_inexistente_retorna_404(self):
        response = self.client.get("/pagina-inexistente/")
        self.assertEqual(response.status_code, 404)

    def test_administracao_exige_login(self):
        response = self.client.get(reverse("admin:index"))

        self.assertRedirects(
            response,
            f'{reverse("admin:login")}?next={reverse("admin:index")}',
            fetch_redirect_response=False,
        )

    def test_views_de_pedidos_rejeitam_metodos_nao_permitidos_antes_de_consultar_banco(self):
        fabrica = RequestFactory()
        usuario = SimpleNamespace(is_authenticated=True)

        for nome in ("cadastrar_pedido", "editar_pedido", "excluir_pedido"):
            args = [] if nome == "cadastrar_pedido" else [999999]
            url = reverse(nome, args=args)
            rota = resolve(url)

            for metodo in ("PUT", "PATCH", "DELETE"):
                with self.subTest(nome=nome, metodo=metodo):
                    request = fabrica.generic(metodo, url)
                    request.user = usuario

                    response = rota.func(request, **rota.kwargs)

                    self.assertEqual(response.status_code, 405)
                    self.assertEqual(response.headers["Allow"], "GET, POST")