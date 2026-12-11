"""
Área do Agricultor
Agro Conecta

O próprio agricultor entra com CPF e senha e pode:
- ver o painel com o resumo (CAF, produtos e editais compatíveis);
- atualizar os próprios dados e trocar a senha;
- inativar (e reativar) o próprio cadastro;
- cadastrar, editar, inativar, reativar e excluir os próprios produtos;
- ver a compatibilidade com cada edital aberto.

No primeiro acesso, o agricultor cria a senha (a coluna senha_hash começa vazia).
"""

from datetime import date
from decimal import Decimal, InvalidOperation
from functools import wraps

from flask import (
    Blueprint, render_template, request, redirect, url_for, flash, session, g
)
from mysql.connector import Error
from werkzeug.security import generate_password_hash, check_password_hash

from db import consultar, consultar_um, executar
from modulos.agricultores import (
    TIPOS_CADASTRO, limpar_documento, listar_prefeituras, mensagem_erro
)
from modulos.produtos import CATEGORIAS
from servicos.compatibilidade import verificar_compatibilidade


bp = Blueprint("area_agricultor", __name__, url_prefix="/minha-area")

TAMANHO_MINIMO_SENHA = 6


# ---------------------------------------------------------------------
# Login
# ---------------------------------------------------------------------

def login_obrigatorio(funcao):
    """Só deixa entrar na página quem fez login. Guarda o agricultor em g.agricultor."""

    @wraps(funcao)
    def verificar(*args, **kwargs):
        id_agricultor = session.get("id_agricultor")

        if not id_agricultor:
            flash("Entre com seu CPF e senha para continuar.", "erro")
            return redirect(url_for("area_agricultor.entrar"))

        g.agricultor = carregar_agricultor(id_agricultor)

        if g.agricultor is None:
            session.pop("id_agricultor", None)
            flash("Cadastro não encontrado. Entre novamente.", "erro")
            return redirect(url_for("area_agricultor.entrar"))

        return funcao(*args, **kwargs)

    return verificar


def carregar_agricultor(id_agricultor):
    """Dados do agricultor com o município da prefeitura."""

    return consultar_um(
        """
        SELECT a.*, p.municipio, p.uf
        FROM agricultores a
        INNER JOIN prefeitura p
            ON p.id_prefeitura = a.id_prefeitura
        WHERE a.id_agricultor = %s
        """,
        (id_agricultor,),
    )


@bp.route("/entrar", methods=["GET", "POST"])
def entrar():
    if request.method == "POST":
        cpf = limpar_documento(request.form.get("cpf"))
        senha = request.form.get("senha", "")

        agricultor = consultar_um(
            "SELECT id_agricultor, nome, senha_hash FROM agricultores WHERE cpf = %s",
            (cpf,),
        )

        if agricultor is None:
            flash("CPF não encontrado. Procure a prefeitura para fazer seu cadastro.", "erro")
            return render_template("area_agricultor/entrar.html", cpf=cpf)

        if not agricultor["senha_hash"]:
            flash("Este é o seu primeiro acesso. Crie uma senha.", "ok")
            return redirect(url_for("area_agricultor.primeiro_acesso", cpf=cpf))

        if not check_password_hash(agricultor["senha_hash"], senha):
            flash("CPF ou senha incorretos.", "erro")
            return render_template("area_agricultor/entrar.html", cpf=cpf)

        session.clear()
        session["id_agricultor"] = agricultor["id_agricultor"]
        session["nome_agricultor"] = agricultor["nome"]
        return redirect(url_for("area_agricultor.painel"))

    return render_template("area_agricultor/entrar.html", cpf="")


@bp.route("/primeiro-acesso", methods=["GET", "POST"])
def primeiro_acesso():
    cpf = limpar_documento(request.values.get("cpf"))

    if request.method == "POST":
        senha = request.form.get("senha", "")
        confirmar = request.form.get("confirmar", "")

        agricultor = consultar_um(
            "SELECT id_agricultor, nome, senha_hash FROM agricultores WHERE cpf = %s",
            (cpf,),
        )

        if agricultor is None:
            flash("CPF não encontrado.", "erro")
        elif agricultor["senha_hash"]:
            flash("Este CPF já tem senha. Use a tela de entrar.", "erro")
            return redirect(url_for("area_agricultor.entrar"))
        elif len(senha) < TAMANHO_MINIMO_SENHA:
            flash(f"A senha deve ter pelo menos {TAMANHO_MINIMO_SENHA} caracteres.", "erro")
        elif senha != confirmar:
            flash("As senhas não são iguais.", "erro")
        else:
            executar(
                "UPDATE agricultores SET senha_hash = %s WHERE id_agricultor = %s",
                (generate_password_hash(senha), agricultor["id_agricultor"]),
            )
            session.clear()
            session["id_agricultor"] = agricultor["id_agricultor"]
            session["nome_agricultor"] = agricultor["nome"]
            flash("Senha criada. Bem-vindo à sua área!", "ok")
            return redirect(url_for("area_agricultor.painel"))

    return render_template("area_agricultor/primeiro_acesso.html", cpf=cpf)


@bp.route("/sair")
def sair():
    session.pop("id_agricultor", None)
    session.pop("nome_agricultor", None)
    flash("Você saiu da sua área.", "ok")
    return redirect(url_for("area_agricultor.entrar"))


# ---------------------------------------------------------------------
# Painel
# ---------------------------------------------------------------------

def editais_abertos():
    """Editais abertos e ainda dentro do prazo."""

    return consultar(
        """
        SELECT
            e.id_edital, e.titulo, e.data_abertura, e.data_encerramento,
            e.exige_caf, e.id_prefeitura, p.municipio, p.uf
        FROM editais e
        INNER JOIN prefeitura p
            ON p.id_prefeitura = e.id_prefeitura
        WHERE e.status = 'aberto'
          AND e.data_encerramento >= CURDATE()
        ORDER BY e.data_encerramento
        """
    )


def analisar_editais(agricultor):
    """Roda o motor para cada edital aberto. Os compatíveis aparecem primeiro."""

    resultados = []

    for edital in editais_abertos():
        resultado = verificar_compatibilidade(agricultor["id_agricultor"], edital["id_edital"])
        resultado["edital"] = edital
        resultado["meu_municipio"] = edital["id_prefeitura"] == agricultor["id_prefeitura"]
        resultados.append(resultado)

    ordem = {"compativel": 0, "parcial": 1, "incompativel": 2}
    resultados.sort(key=lambda r: (ordem[r["situacao"]], r["edital"]["data_encerramento"]))
    return resultados


@bp.route("/")
@login_obrigatorio
def painel():
    agricultor = g.agricultor

    totais_produtos = consultar_um(
        """
        SELECT
            COALESCE(SUM(status = 'ativo'), 0) AS ativos,
            COALESCE(SUM(status = 'inativo'), 0) AS inativos
        FROM agricultor_produto
        WHERE id_agricultor = %s
        """,
        (agricultor["id_agricultor"],),
    )

    resultados = analisar_editais(agricultor)

    resumo = {
        "compativel": sum(1 for r in resultados if r["situacao"] == "compativel"),
        "parcial": sum(1 for r in resultados if r["situacao"] == "parcial"),
        "incompativel": sum(1 for r in resultados if r["situacao"] == "incompativel"),
    }

    return render_template(
        "area_agricultor/painel.html",
        agricultor=agricultor,
        totais_produtos=totais_produtos,
        resultados=resultados[:5],
        total_editais=len(resultados),
        resumo=resumo,
    )


# ---------------------------------------------------------------------
# Meus dados, senha, inativar/reativar cadastro
# ---------------------------------------------------------------------

def ler_meus_dados():
    f = request.form
    return {
        "tipo_cadastro": f.get("tipo_cadastro", "").strip(),
        "nome": f.get("nome", "").strip(),
        "caf": f.get("caf", "").strip().upper(),
        "cnpj": limpar_documento(f.get("cnpj")),
        "telefone": f.get("telefone", "").strip(),
        "email": f.get("email", "").strip(),
        "id_prefeitura": f.get("id_prefeitura", type=int),
        "cep": limpar_documento(f.get("cep")),
        "logradouro": f.get("logradouro", "").strip(),
        "numero": f.get("numero", "").strip(),
        "complemento": f.get("complemento", "").strip(),
        "bairro": f.get("bairro", "").strip(),
    }


def validar_meus_dados(dados):
    if dados["tipo_cadastro"] not in TIPOS_CADASTRO:
        return "Selecione um tipo de cadastro válido."
    if not dados["nome"]:
        return "O nome é obrigatório."
    if len(dados["nome"]) > 150:
        return "O nome deve ter no máximo 150 caracteres."
    if len(dados["caf"]) > 30:
        return "O CAF deve ter no máximo 30 caracteres."
    if dados["cnpj"] and len(dados["cnpj"]) != 14:
        return "O CNPJ deve ter 14 números."
    if dados["email"] and "@" not in dados["email"]:
        return "Informe um e-mail válido."
    if not dados["id_prefeitura"]:
        return "Selecione o seu município."
    if consultar_um(
        "SELECT id_prefeitura FROM prefeitura WHERE id_prefeitura = %s",
        (dados["id_prefeitura"],),
    ) is None:
        return "O município selecionado não existe."
    if dados["cep"] and len(dados["cep"]) != 8:
        return "O CEP deve ter 8 números."
    return None


@bp.route("/meus-dados", methods=["GET", "POST"])
@login_obrigatorio
def meus_dados():
    agricultor = g.agricultor

    if request.method == "POST":
        dados = ler_meus_dados()
        erro = validar_meus_dados(dados)

        if not erro:
            try:
                executar(
                    """
                    UPDATE agricultores SET
                        tipo_cadastro = %s, nome = %s, caf = %s, cnpj = %s,
                        telefone = %s, email = %s, id_prefeitura = %s,
                        cep = %s, logradouro = %s, numero = %s,
                        complemento = %s, bairro = %s
                    WHERE id_agricultor = %s
                    """,
                    (
                        dados["tipo_cadastro"], dados["nome"],
                        dados["caf"] or None, dados["cnpj"] or None,
                        dados["telefone"] or None, dados["email"] or None,
                        dados["id_prefeitura"], dados["cep"] or None,
                        dados["logradouro"] or None, dados["numero"] or None,
                        dados["complemento"] or None, dados["bairro"] or None,
                        agricultor["id_agricultor"],
                    ),
                )
                session["nome_agricultor"] = dados["nome"]
                flash("Seus dados foram atualizados.", "ok")
                return redirect(url_for("area_agricultor.meus_dados"))
            except Error as e:
                erro = mensagem_erro(e)

        flash(erro, "erro")
        dados["cpf"] = agricultor["cpf"]
        dados["status"] = agricultor["status"]
        agricultor = dados

    return render_template(
        "area_agricultor/meus_dados.html",
        agricultor=agricultor,
        tipos_cadastro=TIPOS_CADASTRO,
        prefeituras=listar_prefeituras(agricultor.get("id_prefeitura")),
    )


@bp.route("/alterar-senha", methods=["POST"])
@login_obrigatorio
def alterar_senha():
    atual = request.form.get("senha_atual", "")
    nova = request.form.get("nova_senha", "")
    confirmar = request.form.get("confirmar", "")

    if not check_password_hash(g.agricultor["senha_hash"] or "", atual):
        flash("A senha atual está incorreta.", "erro")
    elif len(nova) < TAMANHO_MINIMO_SENHA:
        flash(f"A nova senha deve ter pelo menos {TAMANHO_MINIMO_SENHA} caracteres.", "erro")
    elif nova != confirmar:
        flash("As novas senhas não são iguais.", "erro")
    else:
        executar(
            "UPDATE agricultores SET senha_hash = %s WHERE id_agricultor = %s",
            (generate_password_hash(nova), g.agricultor["id_agricultor"]),
        )
        flash("Senha alterada.", "ok")

    return redirect(url_for("area_agricultor.meus_dados"))


@bp.route("/inativar-cadastro", methods=["POST"])
@login_obrigatorio
def inativar_cadastro():
    # Não apaga nada: só muda o status. O agricultor pode reativar depois.
    executar(
        "UPDATE agricultores SET status = 'inativo' WHERE id_agricultor = %s",
        (g.agricultor["id_agricultor"],),
    )
    flash(
        "Seu cadastro foi inativado. Você não aparece mais para os editais "
        "até reativar.",
        "ok",
    )
    return redirect(url_for("area_agricultor.painel"))


@bp.route("/reativar-cadastro", methods=["POST"])
@login_obrigatorio
def reativar_cadastro():
    executar(
        "UPDATE agricultores SET status = 'ativo' WHERE id_agricultor = %s",
        (g.agricultor["id_agricultor"],),
    )
    flash("Seu cadastro foi reativado.", "ok")
    return redirect(url_for("area_agricultor.painel"))


# ---------------------------------------------------------------------
# Meus produtos
# ---------------------------------------------------------------------

def catalogo_produtos():
    return consultar(
        """
        SELECT id_produto, nome, categoria, unidade_padrao
        FROM produtos
        WHERE status = 'ativo'
        ORDER BY nome
        """
    )


def carregar_meu_produto(id_produto):
    return consultar_um(
        """
        SELECT
            ap.id_produto, ap.quantidade, ap.preco_por_kg, ap.observacao, ap.status,
            p.nome, p.categoria, p.unidade_padrao
        FROM agricultor_produto ap
        INNER JOIN produtos p
            ON p.id_produto = ap.id_produto
        WHERE ap.id_agricultor = %s
          AND ap.id_produto = %s
        """,
        (g.agricultor["id_agricultor"], id_produto),
    )


def ler_decimal(texto, obrigatorio):
    """Converte '12,5' em Decimal. Devolve (valor, erro)."""

    texto = (texto or "").strip().replace(",", ".")

    if not texto:
        return (None, "obrigatório") if obrigatorio else (None, None)

    try:
        valor = Decimal(texto)
    except InvalidOperation:
        return None, "inválido"

    if not valor.is_finite() or valor < 0 or valor > Decimal("99999999.99"):
        return None, "inválido"

    if valor.as_tuple().exponent < -2:
        return None, "deve ter no máximo 2 casas decimais"

    return valor, None


def ler_quantidade_preco():
    """Lê quantidade, preço e observação do formulário. Devolve (dados, erro)."""

    quantidade, erro_qtd = ler_decimal(request.form.get("quantidade"), obrigatorio=True)
    preco, erro_preco = ler_decimal(request.form.get("preco_por_kg"), obrigatorio=False)
    observacao = request.form.get("observacao", "").strip()

    dados = {
        "quantidade": request.form.get("quantidade", ""),
        "preco_por_kg": request.form.get("preco_por_kg", ""),
        "observacao": observacao,
    }

    if erro_qtd:
        return dados, f"Quantidade {erro_qtd}."
    if preco is not None and preco == 0:
        return dados, "O preço por kg deve ser maior que zero."
    if erro_preco:
        return dados, f"Preço por kg {erro_preco}."
    if len(observacao) > 255:
        return dados, "A observação deve ter no máximo 255 caracteres."

    dados["quantidade_decimal"] = quantidade
    dados["preco_decimal"] = preco
    return dados, None


@bp.route("/produtos")
@login_obrigatorio
def produtos():
    meus = consultar(
        """
        SELECT
            ap.id_produto, ap.quantidade, ap.preco_por_kg, ap.observacao, ap.status,
            p.nome, p.categoria, p.unidade_padrao
        FROM agricultor_produto ap
        INNER JOIN produtos p
            ON p.id_produto = ap.id_produto
        WHERE ap.id_agricultor = %s
        ORDER BY ap.status, p.nome
        """,
        (g.agricultor["id_agricultor"],),
    )
    return render_template("area_agricultor/produtos.html", produtos=meus)


@bp.route("/produtos/novo", methods=["GET", "POST"])
@login_obrigatorio
def produto_novo():
    id_agricultor = g.agricultor["id_agricultor"]
    dados = {}

    if request.method == "POST":
        dados, erro = ler_quantidade_preco()
        dados["id_produto"] = request.form.get("id_produto", "")
        dados["novo_nome"] = request.form.get("novo_nome", "").strip()
        dados["nova_categoria"] = request.form.get("nova_categoria", "")

        id_produto = None

        if not erro:
            if dados["id_produto"] == "novo":
                # Produto que ainda não existe no catálogo
                if not dados["novo_nome"]:
                    erro = "Informe o nome do novo produto."
                elif len(dados["novo_nome"]) > 100:
                    erro = "O nome do produto deve ter no máximo 100 caracteres."
                elif dados["nova_categoria"] not in CATEGORIAS:
                    erro = "Escolha a categoria do novo produto."
                else:
                    existente = consultar_um(
                        "SELECT id_produto, status FROM produtos WHERE LOWER(nome) = LOWER(%s)",
                        (dados["novo_nome"],),
                    )
                    if existente:
                        id_produto = existente["id_produto"]
                        if existente["status"] != "ativo":
                            erro = "Esse produto está inativo no catálogo. Fale com a prefeitura."
                    else:
                        executar(
                            "INSERT INTO produtos (nome, categoria, unidade_padrao) "
                            "VALUES (%s, %s, 'kg')",
                            (dados["novo_nome"], dados["nova_categoria"]),
                        )
                        id_produto = consultar_um(
                            "SELECT id_produto FROM produtos WHERE nome = %s "
                            "ORDER BY id_produto DESC LIMIT 1",
                            (dados["novo_nome"],),
                        )["id_produto"]
            elif dados["id_produto"].isdigit():
                produto = consultar_um(
                    "SELECT id_produto FROM produtos WHERE id_produto = %s AND status = 'ativo'",
                    (int(dados["id_produto"]),),
                )
                if produto is None:
                    erro = "Produto não encontrado no catálogo."
                else:
                    id_produto = produto["id_produto"]
            else:
                erro = "Escolha um produto do catálogo ou cadastre um novo."

        if not erro and carregar_meu_produto(id_produto):
            erro = "Você já cadastrou esse produto. Use o botão Editar na sua lista."

        if not erro:
            try:
                executar(
                    """
                    INSERT INTO agricultor_produto
                        (id_agricultor, id_produto, quantidade, preco_por_kg, observacao)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (
                        id_agricultor, id_produto,
                        str(dados["quantidade_decimal"]),
                        str(dados["preco_decimal"]) if dados["preco_decimal"] else None,
                        dados["observacao"] or None,
                    ),
                )
                flash("Produto cadastrado.", "ok")
                return redirect(url_for("area_agricultor.produtos"))
            except Error as e:
                erro = f"Não foi possível salvar o produto: {e.msg}"

        flash(erro, "erro")

    return render_template(
        "area_agricultor/produto_form.html",
        produto=dados,
        catalogo=catalogo_produtos(),
        categorias=CATEGORIAS,
        editando=False,
    )


@bp.route("/produtos/<int:id_produto>/editar", methods=["GET", "POST"])
@login_obrigatorio
def produto_editar(id_produto):
    produto = carregar_meu_produto(id_produto)

    if produto is None:
        flash("Produto não encontrado na sua lista.", "erro")
        return redirect(url_for("area_agricultor.produtos"))

    if request.method == "POST":
        dados, erro = ler_quantidade_preco()

        if not erro:
            executar(
                """
                UPDATE agricultor_produto
                SET quantidade = %s, preco_por_kg = %s, observacao = %s
                WHERE id_agricultor = %s AND id_produto = %s
                """,
                (
                    str(dados["quantidade_decimal"]),
                    str(dados["preco_decimal"]) if dados["preco_decimal"] else None,
                    dados["observacao"] or None,
                    g.agricultor["id_agricultor"], id_produto,
                ),
            )
            flash("Produto atualizado.", "ok")
            return redirect(url_for("area_agricultor.produtos"))

        flash(erro, "erro")
        produto.update(dados)

    return render_template(
        "area_agricultor/produto_form.html",
        produto=produto,
        catalogo=[],
        categorias=CATEGORIAS,
        editando=True,
    )


def mudar_status_produto(id_produto, status, mensagem):
    linhas = executar(
        "UPDATE agricultor_produto SET status = %s "
        "WHERE id_agricultor = %s AND id_produto = %s",
        (status, g.agricultor["id_agricultor"], id_produto),
    )
    flash(mensagem if linhas else "Produto não encontrado na sua lista.", "ok" if linhas else "erro")
    return redirect(url_for("area_agricultor.produtos"))


@bp.route("/produtos/<int:id_produto>/inativar", methods=["POST"])
@login_obrigatorio
def produto_inativar(id_produto):
    return mudar_status_produto(
        id_produto, "inativo",
        "Produto inativado. Ele não conta mais na compatibilidade com os editais.",
    )


@bp.route("/produtos/<int:id_produto>/ativar", methods=["POST"])
@login_obrigatorio
def produto_ativar(id_produto):
    return mudar_status_produto(id_produto, "ativo", "Produto reativado.")


@bp.route("/produtos/<int:id_produto>/excluir", methods=["POST"])
@login_obrigatorio
def produto_excluir(id_produto):
    # Apaga só o produto da lista deste agricultor.
    # O produto continua no catálogo, porque outros agricultores e editais usam.
    linhas = executar(
        "DELETE FROM agricultor_produto WHERE id_agricultor = %s AND id_produto = %s",
        (g.agricultor["id_agricultor"], id_produto),
    )
    if linhas:
        flash("Produto excluído da sua lista.", "ok")
    else:
        flash("Produto não encontrado na sua lista.", "erro")
    return redirect(url_for("area_agricultor.produtos"))


# ---------------------------------------------------------------------
# Editais e compatibilidade
# ---------------------------------------------------------------------

@bp.route("/editais")
@login_obrigatorio
def editais():
    resultados = analisar_editais(g.agricultor)
    return render_template(
        "area_agricultor/editais.html",
        agricultor=g.agricultor,
        resultados=resultados,
    )


@bp.route("/editais/<int:id_edital>")
@login_obrigatorio
def edital(id_edital):
    dados_edital = consultar_um(
        """
        SELECT
            e.id_edital, e.titulo, e.descricao, e.telefone, e.data_abertura,
            e.data_encerramento, e.exige_caf, e.status,
            p.razao_social, p.municipio, p.uf
        FROM editais e
        INNER JOIN prefeitura p
            ON p.id_prefeitura = e.id_prefeitura
        WHERE e.id_edital = %s
        """,
        (id_edital,),
    )

    if dados_edital is None:
        flash("Edital não encontrado.", "erro")
        return redirect(url_for("area_agricultor.editais"))

    resultado = verificar_compatibilidade(g.agricultor["id_agricultor"], id_edital)

    return render_template(
        "area_agricultor/edital.html",
        agricultor=g.agricultor,
        edital=dados_edital,
        resultado=resultado,
        hoje=date.today(),
    )
