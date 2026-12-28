from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView

from .forms.auth_forms import LoginEmailForm
from . import views


urlpatterns = [
    path('', views.inicio, name='inicio'),

    path('catalogo/', views.catalogo, name='catalogo'),

    path('pedidos/', views.pedidos, name='pedidos'),

    path('ola/<str:nome>/', views.saudacao, name='saudacao'),

    path('sobre/', views.sobre, name='sobre'),

    path(
        'pedidos/novo/',
        views.cadastrar_pedido,
        name='cadastrar_pedido'
    ),

    path(
        'pedidos/<int:pedido_id>/editar/',
        views.editar_pedido,
        name='editar_pedido'
    ),

    path(
        'pedidos/<int:pedido_id>/excluir/',
        views.excluir_pedido,
        name='excluir_pedido'
    ),

    path(
        'produtos/novo/',
        views.cadastrar_produto,
        name='cadastrar_produto'
    ),

    path(
        'categorias/nova/',
        views.cadastrar_categoria,
        name='cadastrar_categoria'
    ),

    path(
        'produtos/<int:produto_id>/editar/',
        views.editar_produto,
        name='editar_produto'
    ),

    path(
        'produtos/<int:produto_id>/excluir/',
        views.excluir_produto,
        name='excluir_produto'
    ),

    path(
        'entrar/',
        LoginView.as_view(
            template_name='core/login.html',
            authentication_form=LoginEmailForm,
            redirect_authenticated_user=True,
            next_page='inicio',
        ),
        name='login'
    ),

    path(
        'cadastrar/',
        views.cadastrar_usuario,
        name='signup'
    ),

    path(
        'sair/',
        LogoutView.as_view(
            next_page='login'
        ),
        name='logout'
    ),

    path('vitrine/', views.vitrine, name='vitrine'),
]