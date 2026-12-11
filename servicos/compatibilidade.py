"""
Motor de compatibilidade
Agro Conecta

Responsabilidades:
- Consultar os produtos de um agricultor.
- Consultar os produtos solicitados por um edital.
- Comparar os produtos disponíveis com os solicitados.
- Verificar as quantidades.
- Retornar o resultado da compatibilidade.
"""

from decimal import Decimal

from db import consultar, consultar_um


def verificar_compatibilidade(id_agricultor, id_editais):
    """
    Verifica se um agricultor atende aos produtos e quantidades
    solicitados em um edital.
    """

    resultado = {
        "id_agricultor": id_agricultor,
        "id_editais": id_editais,
        "compativel": False,
        "mensagem": "",
        "produtos_compativeis": [],
        "produtos_insuficientes": [],
        "produtos_faltantes": []
    }

    # Verifica se o agricultor existe e está ativo.
    agricultor = consultar_um(
        """
        SELECT id_agricultor, nome, status
        FROM agricultores
        WHERE id_agricultor = %s
        """,
        (id_agricultor,)
    )

    if not agricultor:
        resultado["mensagem"] = "Agricultor não encontrado."
        return resultado

    if agricultor["status"] != "ativo":
        resultado["mensagem"] = "O agricultor está inativo."
        return resultado

    # Verifica se o edital existe e está aberto.
    edital = consultar_um(
        """
        SELECT id_editais, titulo, status
        FROM editais
        WHERE id_editais = %s
        """,
        (id_editais,)
    )

    if not edital:
        resultado["mensagem"] = "Edital não encontrado."
        return resultado

    if edital["status"] != "aberto":
        resultado["mensagem"] = "O edital não está aberto."
        return resultado

    # Busca os produtos e quantidades disponíveis do agricultor.
    produtos_agricultor = consultar(
        """
        SELECT
            p.id_produto,
            p.nome,
            p.unidade_padrao,
            ap.quantidade
        FROM agricultor_produto ap
        INNER JOIN produtos p
            ON p.id_produto = ap.id_produto
        WHERE ap.id_agricultor = %s
        """,
        (id_agricultor,)
    )

    # Busca os produtos e quantidades solicitadas pelo edital.
    produtos_edital = consultar(
        """
        SELECT
            p.id_produto,
            p.nome,
            p.unidade_padrao,
            ep.quantidade_solicitada
        FROM editais_produto ep
        INNER JOIN produtos p
            ON p.id_produto = ep.id_produto
        WHERE ep.id_editais = %s
        """,
        (id_editais,)
    )

    if not produtos_edital:
        resultado["mensagem"] = (
            "O edital ainda não possui produtos cadastrados."
        )
        return resultado

    # Organiza os produtos do agricultor para facilitar a comparação.
    produtos_disponiveis = {
        produto["id_produto"]: produto
        for produto in produtos_agricultor
    }

    # Compara cada produto solicitado pelo edital.
    for produto_edital in produtos_edital:

        id_produto = produto_edital["id_produto"]

        quantidade_solicitada = Decimal(
            str(produto_edital["quantidade_solicitada"])
        )

        produto_agricultor = produtos_disponiveis.get(id_produto)

        # O agricultor não possui o produto solicitado.
        if produto_agricultor is None:

            resultado["produtos_faltantes"].append({
                "id_produto": id_produto,
                "nome": produto_edital["nome"],
                "unidade": produto_edital["unidade_padrao"],
                "quantidade_solicitada": quantidade_solicitada
            })

            continue

        quantidade_disponivel = Decimal(
            str(produto_agricultor["quantidade"])
        )

        # O agricultor possui o produto, mas não a quantidade necessária.
        if quantidade_disponivel < quantidade_solicitada:

            resultado["produtos_insuficientes"].append({
                "id_produto": id_produto,
                "nome": produto_edital["nome"],
                "unidade": produto_edital["unidade_padrao"],
                "quantidade_solicitada": quantidade_solicitada,
                "quantidade_disponivel": quantidade_disponivel,
                "quantidade_faltante": (
                    quantidade_solicitada - quantidade_disponivel
                )
            })

            continue

        # O produto e a quantidade atendem ao edital.
        resultado["produtos_compativeis"].append({
            "id_produto": id_produto,
            "nome": produto_edital["nome"],
            "unidade": produto_edital["unidade_padrao"],
            "quantidade_solicitada": quantidade_solicitada,
            "quantidade_disponivel": quantidade_disponivel
        })

    # O agricultor precisa atender a todos os produtos solicitados.
    if (
        not resultado["produtos_faltantes"]
        and not resultado["produtos_insuficientes"]
    ):
        resultado["compativel"] = True
        resultado["mensagem"] = (
            "Agricultor compatível com o edital."
        )

    else:
        resultado["mensagem"] = (
            "Agricultor não atende a todos os requisitos de produtos "
            "e quantidades do edital."
        )

    return resultado