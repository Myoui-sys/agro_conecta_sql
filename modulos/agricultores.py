
"""Módulo de cadastro de agricultores."""

import re

from flask import Blueprint, render_template, request, redirect, url_for, flash
from mysql.connector import Error

from db import consultar, consultar_um, executar


bp = Blueprint("agricultores", __name__, url_prefix="/agricultores")


TIPOS_CADASTRO = [
    "individual",
    "associacao",
    "cooperativa"
]

STATUS = [
    "ativo",
    "inativo"
]


def limpar_documento(valor):
    """Remove pontos, traços, barras e outros caracteres não numéricos."""
    return re.sub(r"\D", "", valor or "")


def listar_agricultores():
    return consultar(
        """
        SELECT
            id_agricultor,
            tipo_cadastro,
            nome,
            cpf,
            caf,
            cnpj,
            telefone,
            email,
            municipio,
            uf,
            status
        FROM agricultores
        ORDER BY nome
        """
    )


def ler_formulario():
    return {
        "tipo_cadastro": request.form.get("tipo_cadastro", "").strip(),
        "nome": request.form.get("nome", "").strip(),
        "cpf": limpar_documento(request.form.get("cpf")),
        "caf": request.form.get("caf", "").strip(),
        "cnpj": limpar_documento(request.form.get("cnpj")),
        "telefone": request.form.get("telefone", "").strip(),
        "email": request.form.get("email", "").strip(),
        "municipio": request.form.get("municipio", "").strip(),
        "uf": request.form.get("uf", "").strip().upper(),
        "cep": limpar_documento(request.form.get("cep")),
        "logradouro": request.form.get("logradouro", "").strip(),
        "numero": request.form.get("numero", "").strip(),
        "complemento": request.form.get("complemento", "").strip(),
        "bairro": request.form.get("bairro", "").strip(),
        "status": request.form.get("status", "ativo").strip()
    }


def validar(dados):
    if dados["tipo_cadastro"] not in TIPOS_CADASTRO:
        return "Selecione um tipo de cadastro válido."

    if not dados["nome"]:
        return "O nome é obrigatório."

    if len(dados["nome"]) > 150:
        return "O nome deve ter no máximo 150 caracteres."

    if len(dados["cpf"]) != 11:
        return "Informe um CPF com 11 números."

    if dados["caf"] and len(dados["caf"]) > 30:
        return "O CAF deve ter no máximo 30 caracteres."

    if dados["cnpj"] and len(dados["cnpj"]) != 14:
        return "O CNPJ deve ter 14 números."

    if dados["status"] not in STATUS:
        return "Selecione um status válido."

    if dados["uf"] and len(dados["uf"]) != 2:
        return "A UF deve ter 2 letras."

    if dados["cep"] and len(dados["cep"]) != 8:
        return "O CEP deve ter 8 números."

    return None


def carregar_agricultor(id_agricultor):
    return consultar_um(
        """
        SELECT *
        FROM agricultores
        WHERE id_agricultor = %s
        """,
        (id_agricultor,)
    )


@bp.route("/")
def listar():
    agricultores = listar_agricultores()

    return render_template(
        "agricultores/lista.html",
        agricultores=agricultores
    )


@bp.route("/novo", methods=["GET", "POST"])
def novo():

    if request.method == "POST":
        dados = ler_formulario()

        erro = validar(dados)

        if erro:
            flash(erro, "erro")

            return render_template(
                "agricultores/form.html",
                agricultor=dados,
                tipos_cadastro=TIPOS_CADASTRO,
                titulo="Cadastrar agricultor"
            )

        try:
            executar(
                """
                INSERT INTO agricultores (
                    tipo_cadastro,
                    nome,
                    cpf,
                    caf,
                    cnpj,
                    telefone,
                    email,
                    municipio,
                    uf,
                    cep,
                    logradouro,
                    numero,
                    complemento,
                    bairro,
                    status
                )
                VALUES (
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s,
                    %s, %s, %s, %s, %s
                )
                """,
                (
                    dados["tipo_cadastro"],
                    dados["nome"],
                    dados["cpf"],
                    dados["caf"] or None,
                    dados["cnpj"] or None,
                    dados["telefone"] or None,
                    dados["email"] or None,
                    dados["municipio"] or None,
                    dados["uf"] or None,
                    dados["cep"] or None,
                    dados["logradouro"] or None,
                    dados["numero"] or None,
                    dados["complemento"] or None,
                    dados["bairro"] or None,
                    dados["status"]
                )
            )

            flash("Agricultor cadastrado com sucesso!", "ok")

            return redirect(url_for("agricultores.listar"))

        except Error as e:
            if e.errno == 1062:
                flash(
                    "CPF ou CNPJ já cadastrado no sistema.",
                    "erro"
                )
            else:
                flash(
                    f"Não foi possível cadastrar o agricultor: {e.msg}",
                    "erro"
                )

            return render_template(
                "agricultores/form.html",
                agricultor=dados,
                tipos_cadastro=TIPOS_CADASTRO,
                titulo="Cadastrar agricultor"
            )

    return render_template(
        "agricultores/form.html",
        agricultor={},
        tipos_cadastro=TIPOS_CADASTRO,
        titulo="Cadastrar agricultor"
    )


@bp.route("/editar/<int:id_agricultor>", methods=["GET", "POST"])
def editar(id_agricultor):

    agricultor = carregar_agricultor(id_agricultor)

    if not agricultor:
        flash("Agricultor não encontrado.", "erro")
        return redirect(url_for("agricultores.listar"))

    if request.method == "POST":
        dados = ler_formulario()

        erro = validar(dados)

        if erro:
            flash(erro, "erro")

            return render_template(
                "agricultores/form.html",
                agricultor=dados,
                tipos_cadastro=TIPOS_CADASTRO,
                titulo="Editar agricultor"
            )

        try:
            executar(
                """
                UPDATE agricultores
                SET
                    tipo_cadastro = %s,
                    nome = %s,
                    cpf = %s,
                    caf = %s,
                    cnpj = %s,
                    telefone = %s,
                    email = %s,
                    municipio = %s,
                    uf = %s,
                    cep = %s,
                    logradouro = %s,
                    numero = %s,
                    complemento = %s,
                    bairro = %s,
                    status = %s
                WHERE id_agricultor = %s
                """,
                (
                    dados["tipo_cadastro"],
                    dados["nome"],
                    dados["cpf"],
                    dados["caf"] or None,
                    dados["cnpj"] or None,
                    dados["telefone"] or None,
                    dados["email"] or None,
                    dados["municipio"] or None,
                    dados["uf"] or None,
                    dados["cep"] or None,
                    dados["logradouro"] or None,
                    dados["numero"] or None,
                    dados["complemento"] or None,
                    dados["bairro"] or None,
                    dados["status"],
                    id_agricultor
                )
            )

            flash("Agricultor atualizado com sucesso!", "ok")

            return redirect(url_for("agricultores.listar"))

        except Error as e:
            if e.errno == 1062:
                flash(
                    "CPF ou CNPJ já cadastrado em outro registro.",
                    "erro"
                )
            else:
                flash(
                    f"Não foi possível atualizar o agricultor: {e.msg}",
                    "erro"
                )

            return render_template(
                "agricultores/form.html",
                agricultor=dados,
                tipos_cadastro=TIPOS_CADASTRO,
                titulo="Editar agricultor"
            )

    return render_template(
        "agricultores/form.html",
        agricultor=agricultor,
        tipos_cadastro=TIPOS_CADASTRO,
        titulo="Editar agricultor"
    )


@bp.route("/inativar/<int:id_agricultor>", methods=["POST"])
def inativar(id_agricultor):

    agricultor = carregar_agricultor(id_agricultor)

    if not agricultor:
        flash("Agricultor não encontrado.", "erro")
        return redirect(url_for("agricultores.listar"))

    executar(
        """
        UPDATE agricultores
        SET status = 'inativo'
        WHERE id_agricultor = %s
        """,
        (id_agricultor,)
    )

    flash("Agricultor inativado com sucesso!", "ok")

    return redirect(url_for("agricultores.listar"))
