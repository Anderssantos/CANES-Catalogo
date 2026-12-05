
from decimal import Decimal


def calcular_valor_em_estoque(preco, estoque):
    return preco * estoque


def resumir_catalogo(produtos):
    produtos_calculados = []
    quantidade_total_unidades = 0
    quantidade_indisponiveis = 0
    quantidade_disponiveis = 0
    valor_total_estoque = Decimal("0.00")

    for produto in produtos:
        item = produto.copy()
        preco = Decimal(str(item["preco"]))
        estoque = item["estoque"]

        item["valor_em_estoque"] = calcular_valor_em_estoque(
            preco, estoque
        )

        produtos_calculados.append(item)
        quantidade_total_unidades += estoque
        valor_total_estoque += item["valor_em_estoque"]

        if estoque == 0:
            quantidade_indisponiveis += 1
        else:
            quantidade_disponiveis += 1

    quantidade_produtos = len(produtos_calculados)

    return {
        "produtos": produtos_calculados,
        "quantidade_produtos": quantidade_produtos,
        "total_produtos": quantidade_produtos,
        "quantidade_unidades": quantidade_total_unidades,
        "quantidade_total_unidades": quantidade_total_unidades,
        "quantidade_indisponiveis": quantidade_indisponiveis,
        "quantidade_disponiveis": quantidade_disponiveis,
        "valor_total_estoque": valor_total_estoque,
    }


def calcular_indicadores_pedidos(pedidos):
    pedidos_processados = []
    total_pedidos = 0
    pedidos_pendentes = 0
    pedidos_concluidos = 0
    valor_total = Decimal("0.00")

    for pedido in pedidos:
        item = pedido.copy()
        preco = Decimal(str(item["preco_unitario"]))

        item["valor_total"] = preco * item["quantidade"]
        item["preco"] = preco

        total_pedidos += 1
        valor_total += item["valor_total"]

        if item["situacao"] == "PENDENTE":
            pedidos_pendentes += 1
            item["situacao"] = "Pendente"

        elif item["situacao"] == "CONCLUIDO":
            pedidos_concluidos += 1
            item["situacao"] = "Concluído"

        pedidos_processados.append(item)

    return {
        "pedidos": pedidos_processados,
        "total_pedidos": total_pedidos,
        "pedidos_pendentes": pedidos_pendentes,
        "pedidos_concluidos": pedidos_concluidos,
        "valor_total": valor_total,
        "valor_total_pedidos": valor_total,
    }
