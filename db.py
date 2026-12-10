
"""Funções para conversar com o MySQL.

Todo o sistema usa só estas três funções:
- consultar(sql, parametros)  -> lista de dicionários (para SELECT)
- consultar_um(sql, parametros) -> um dicionário ou None
- executar(sql, parametros)   -> número de linhas afetadas (INSERT, UPDATE, DELETE)
"""
import mysql.connector
from config import BANCO


def conectar():
    return mysql.connector.connect(**BANCO)


def consultar(sql, parametros=()):
    conexao = conectar()
    try:
        cursor = conexao.cursor(dictionary=True)
        cursor.execute(sql, parametros)
        return cursor.fetchall()
    finally:
        conexao.close()


def consultar_um(sql, parametros=()):
    linhas = consultar(sql, parametros)
    if linhas:
        return linhas[0]
    return None


def executar(sql, parametros=()):
    conexao = conectar()
    try:
        cursor = conexao.cursor()
        cursor.execute(sql, parametros)
        conexao.commit()
        return cursor.rowcount
    finally:
        conexao.close()
