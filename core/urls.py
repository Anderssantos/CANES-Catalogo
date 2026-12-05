
from django.urls import path
from . import views


urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("catalogo/", views.catalogo, name="catalogo"),
    path("pedidos/", views.pedidos, name="pedidos"),
    path("ola/<str:nome>/", views.saudacao, name="saudacao"),
    path("sobre/", views.sobre, name="sobre"),

    path("produtos/novo/", views.cadastrar_produto, name="cadastrar_produto"),
    path("produtos/<int:produto_id>/editar/", views.editar_produto, name="editar_produto"),
    path("produtos/<int:produto_id>/excluir/", views.excluir_produto, name="excluir_produto"),

    path("pedidos/novo/", views.cadastrar_pedido, name="cadastrar_pedido"),
    path("pedidos/<int:pedido_id>/editar/", views.editar_pedido, name="editar_pedido"),
    path("pedidos/<int:pedido_id>/excluir/", views.excluir_pedido, name="excluir_pedido"),
]
