from __future__ import annotations

import ast
import json
import re
import unicodedata
from pathlib import Path

import kagglehub
import pandas as pd


ID_CONJUNTO_DADOS = "rounakbanik/the-movies-dataset"
DIRETORIO_BASE = Path(__file__).resolve().parent
DIRETORIO_SAIDA = DIRETORIO_BASE / "prolog"
ARQUIVO_BASE_CONHECIMENTO = DIRETORIO_SAIDA / "knowledge_base.pl"


def normalizar_atomo(valor: object, padrao: str = "desconhecido") -> str:
    if valor is None or pd.isna(valor):
        return padrao

    texto = str(valor).strip()
    if not texto:
        return padrao

    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    texto = texto.lower()
    texto = re.sub(r"[^a-z0-9]+", "_", texto)
    texto = re.sub(r"_+", "_", texto).strip("_")

    if not texto:
        return padrao
    if texto[0].isdigit():
        texto = f"v_{texto}"

    return texto


def analisar_lista_json(valor: object) -> list:
    if valor is None or pd.isna(valor):
        return []

    bruto = str(valor).strip()
    if not bruto or bruto == "[]":
        return []

    try:
        analisado = json.loads(bruto)
    except json.JSONDecodeError:
        try:
            analisado = ast.literal_eval(bruto)
        except Exception:
            return []

    return analisado if isinstance(analisado, list) else []


def primeiro_nome(valor: object) -> str:
    itens = analisar_lista_json(valor)
    for item in itens:
        if isinstance(item, dict) and item.get("name"):
            return normalizar_atomo(item["name"])
        if isinstance(item, str) and item.strip():
            return normalizar_atomo(item)
    return "desconhecido"


def extrair_ano_lancamento(valor: object) -> int | None:
    data = pd.to_datetime(valor, errors="coerce")
    if pd.isna(data):
        return None
    return int(data.year)


def inteiro_seguro(valor: object, padrao: int = 0) -> int:
    try:
        if valor is None or pd.isna(valor):
            return padrao
        return int(float(valor))
    except Exception:
        return padrao


def flutuante_seguro(valor: object, padrao: float = 0.0) -> float:
    try:
        if valor is None or pd.isna(valor):
            return padrao
        return float(valor)
    except Exception:
        return padrao


def formatar_numero(valor: float) -> str:
    return f"{valor:.1f}"


def encontrar_csv_metadados(raiz_conjunto_dados: Path) -> Path:
    candidatos = list(raiz_conjunto_dados.rglob("movies_metadata.csv"))
    if not candidatos:
        raise FileNotFoundError("Arquivo movies_metadata.csv não encontrado no dataset baixado.")
    return candidatos[0]


def construir_fato(linha: pd.Series) -> str | None:
    titulo = normalizar_atomo(linha.get("title"))
    ano_lancamento = extrair_ano_lancamento(linha.get("release_date"))

    if titulo == "desconhecido" or ano_lancamento is None:
        return None

    idioma = normalizar_atomo(linha.get("original_language"))
    genero = primeiro_nome(linha.get("genres"))
    duracao = inteiro_seguro(linha.get("runtime"))
    media_votos = formatar_numero(flutuante_seguro(linha.get("vote_average")))
    quantidade_votos = inteiro_seguro(linha.get("vote_count"))
    empresa = primeiro_nome(linha.get("production_companies"))

    return (
        f"filme({titulo}, {ano_lancamento}, {idioma}, {genero}, "
        f"{duracao}, {media_votos}, {quantidade_votos}, {empresa})."
    )


def principal() -> None:
    DIRETORIO_SAIDA.mkdir(parents=True, exist_ok=True)

    print("Baixando dataset...")
    raiz_conjunto_dados = Path(kagglehub.dataset_download(ID_CONJUNTO_DADOS))
    caminho_csv = encontrar_csv_metadados(raiz_conjunto_dados)

    print(f"Lendo arquivo: {caminho_csv}")
    dataframe = pd.read_csv(caminho_csv, low_memory=False)

    colunas_necessarias = [
        "title",
        "release_date",
        "original_language",
        "genres",
        "runtime",
        "vote_average",
        "vote_count",
        "production_companies",
    ]

    faltantes = [coluna for coluna in colunas_necessarias if coluna not in dataframe.columns]
    if faltantes:
        raise ValueError(f"Colunas ausentes no dataset: {faltantes}")

    fatos: list[str] = []
    for _, linha in dataframe[colunas_necessarias].iterrows():
        fato = construir_fato(linha)
        if fato:
            fatos.append(fato)

    cabecalho = [
        "% Base de conhecimento gerada automaticamente com kagglehub",
        "% Dataset: rounakbanik/the-movies-dataset",
        "% Tabela-fonte: movies_metadata.csv",
        "",
    ]

    ARQUIVO_BASE_CONHECIMENTO.write_text("\n".join(cabecalho + fatos) + "\n", encoding="utf-8")

    print(f"Base de conhecimento gerada em: {ARQUIVO_BASE_CONHECIMENTO}")
    print(f"Total de fatos criados: {len(fatos)}")


if __name__ == "__main__":
    principal()
    if ARQUIVO_BASE_CONHECIMENTO.exists():
        tamanho = ARQUIVO_BASE_CONHECIMENTO.stat().st_size
        print(f"✓ Arquivo criado com sucesso ({tamanho} bytes)")
    else:
        print("✗ Erro: arquivo não foi criado")
        exit(1)