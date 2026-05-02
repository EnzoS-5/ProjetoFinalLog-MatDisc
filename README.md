# ProjetoFinalLog&MatDisc — Knowledge Engine

Projeto da disciplina **Lógica e Matemática Discreta — 2026/1**.

Este projeto monta uma base de conhecimento em **Prolog** a partir do dataset público **`rounakbanik/the-movies-dataset`**, usando a tabela **`movies_metadata.csv`** como fonte única.

## Objetivo

Criar um mecanismo de busca baseado em **Lógica de Primeira Ordem**, gerando fatos e consultas em Prolog a partir de um dataset real.

## Dataset utilizado

- **Dataset:** `rounakbanik/the-movies-dataset`
- **Tabela-fonte:** `movies_metadata.csv`

## Campos selecionados

Foram usados 8 campos da tabela:

1. `title`
2. `release_date`
3. `original_language`
4. `genres`
5. `runtime`
6. `vote_average`
7. `vote_count`
8. `production_companies`

## Estrutura do projeto

- `main.py`  
  Faz o ETL:
  - baixa o dataset com `kagglehub`
  - lê `movies_metadata.csv`
  - normaliza os dados
  - gera a base de conhecimento `prolog/knowledge_base.pl`

- `prolog/regras.pl`  
  Contém predicados auxiliares e regras de consulta.

- `prolog/consultas.pl`  
  Contém consultas de exemplo em Prolog.

- `.gitignore`  
  Ignora arquivos temporários, ambiente virtual e saídas geradas.

- `README.md`  
  Instruções do projeto.

## Como executar

### 1) Criar ambiente virtual

No Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2) Instalar dependências

```powershell
pip install -r requirements.txt
```

### 3) Gerar a base de conhecimento

```powershell
python main.py
```

Isso vai criar:

- `prolog/knowledge_base.pl`

## Como usar no Prolog

Abra o **SWI-Prolog** localmente ou no **SWISH** e carregue:

```prolog
?- [prolog/knowledge_base].
?- [prolog/regras].
```

Depois rode as consultas.

## Consultas de exemplo

### Perguntas Básicas (filtros diretos)

1. **Filmes de um gênero**
```prolog
?- filme_do_genero(drama, Titulo).
```

2. **Filmes em um idioma**
```prolog
?- filme_em_idioma(en, Titulo).
```

### Perguntas Sofisticadas (agregação, ordenação)

3. **Ano mais produtivo**  (Agregação + Ordenação)
```prolog
?- ano_mais_produtivo(Ano, Total).
Ano = 1995, Total = 327
```

4. **Top 10 filmes mais votados**  (Ordenação + Limitação)
```prolog
?- top_filmes_mais_votados(10, Lista).
```

5. **Filmes acima da média**  (Comparação com agregação)
```prolog
?- filmes_acima_da_media(Titulo, Nota).
```

6. **Estatísticas por idioma**  (Agrupamento)
```prolog
?- filmes_por_idioma_com_media(Idioma, Total, MediaNotas).
```

## Observações

- Os nomes foram normalizados para o formato de átomo Prolog:
  - minúsculas
  - sem acentos
  - sem espaços
  - separados por `_`

- O projeto usa apenas:
  - **Python** para o ETL
  - **Prolog** para as consultas

- O arquivo `prolog/consultas.pl` serve como referência para testar as regras.

## Resultado esperado

A execução do script gera uma base com fatos no formato:

```prolog
filme(inception, 2010, en, science_fiction, 148, 8.3, 3432, warner_bros).
```

A partir disso, é possível fazer consultas por:
- gênero
- idioma
- nota mínima
- ano com mais filmes
- ranking de filmes mais votados