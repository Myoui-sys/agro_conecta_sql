
"""
Módulo de produtos solicitados por edital
Agro Conecta

Funcionalidades:
- Listar produtos solicitados em um edital
- Adicionar produtos ao edital
- Informar a quantidade solicitada
- Remover produtos do edital
"""

from decimal import Decimal, InvalidOperation

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from mysql.connector import Error

from db import consultar, consultar_um, executar


bp = Blueprint(
    "edital_produtos",
    __name__,
    url_prefix="/editais/<int:id_edital>/produtos"
)


@bp.route("/", methods=["GET", "POST"])
def listar(id_edital):

    edital = consultar_um(
        """
        SELECT id_edital, titulo, status
        FROM editais
        WHERE id_edital = %s
        """,
        (id_edital,)
    )

    if edital is None:
        flash("Edital não encontrado.", "erro")
        return redirect(url_for("editais.listar"))

    if edital["status"] != "aberto":
        flash("Só é possível alterar produtos de editais abertos.", "erro")
        return redirect(url_for("editais.listar"))

    if request.method == "POST":

        id_produto = request.form.get("id_produto", "").strip()
        quantidade = request.form.get(
            "quantidade_solicitada", ""
        ).strip()

        try:
            id_produto = int(id_produto)

            quantidade = Decimal(
                quantidade.replace(",", ".")
            )

            if id_produto <= 0 or quantidade <= 0:
                raise ValueError

        except (ValueError, InvalidOperation):
            flash(
                "Selecione um produto e informe uma quantidade maior que zero.",
                "erro"
            )

            return redirect(
                url_for("edital_produtos.listar", id_edital=id_edital)
            )

        produto = consultar_um(
            """
            SELECT id_produto
            FROM produtos
            WHERE id_produto = %s
            """,
            (id_produto,)
        )

        if produto is None:
            flash("Produto não encontrado.", "erro")

            return redirect(
                url_for("edital_produtos.listar", id_edital=id_edital)
            )

        existente = consultar_um(
            """
            SELECT id_produto
            FROM editais_produto
            WHERE id_edital = %s
              AND id_produto = %s
            """,
            (id_edital, id_produto)
        )

        if existente:
            flash(
                "Esse produto já está cadastrado neste edital.",
                "erro"
            )

            return redirect(
                url_for("edital_produtos.listar", id_edital=id_edital)
            )

        try:
            executar(
                """
                INSERT INTO editais_produto
                (
                    id_edital,
                    id_produto,
                    quantidade_solicitada
                )
                VALUES (%s, %s, %s)
                """,
                (id_edital, id_produto, str(quantidade))
            )

            flash("Produto adicionado ao edital com sucesso!", "ok")

        except Error as erro:
            flash(
                f"Não foi possível adicionar o produto: {erro.msg}",
                "erro"
            )

        return redirect(
            url_for("edital_produtos.listar", id_edital=id_edital)
        )

    produtos_edital = consultar(
        """
        SELECT
            p.id_produto,
            p.nome,
            p.categoria,
            p.unidade_padrao,
            ep.quantidade_solicitada
        FROM editais_produto ep
        INNER JOIN produtos p
            ON p.id_produto = ep.id_produto
        WHERE ep.id_edital = %s
        ORDER BY p.nome
        """,
        (id_edital,)
    )

    catalogo = consultar(
        """
        SELECT
            id_produto,
            nome,
            categoria,
            unidade_padrao
        FROM produtos
        ORDER BY nome
        """
    )

    return render_template(
        "editais/produtos.html",
        edital=edital,
        produtos_edital=produtos_edital,
        catalogo=catalogo,
        id_edital=id_edital
    )


@bp.route("/remover/<int:id_produto>", methods=["POST"])
def remover(id_edital, id_produto):

    edital = consultar_um(
        """
        SELECT id_edital, status
        FROM editais
        WHERE id_edital = %s
        """,
        (id_edital,)
    )

    if edital is None:
        flash("Edital não encontrado.", "erro")

    elif edital["status"] != "aberto":
        flash("Não é possível alterar um edital que não está aberto.", "erro")

    else:
        try:
            executar(
                """
                DELETE FROM editais_produto
                WHERE id_edital = %s
                  AND id_produto = %s
                """,
                (id_edital, id_produto)
            )

            flash("Produto removido do edital.", "ok")

        except Error as erro:
            flash(
                f"Não foi possível remover o produto: {erro.msg}",
                "erro"
            )

    return redirect(
        url_for("edital_produtos.listar", id_edital=id_edital)
    )
