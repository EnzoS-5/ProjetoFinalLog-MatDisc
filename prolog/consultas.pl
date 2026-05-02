% filepath: c:\Users\ezsan\Desktop\Enzo\Materias aula\ProjetoFinalMatDisc\prolog\consultas.pl

% ========== CONSULTAS BÁSICAS (Filtros Diretos) ==========

% Pergunta Básica 1: Quais são todos os filmes de drama?
% ?- filme_do_genero(drama, Titulo), write(Titulo), nl, fail ; true.

% Pergunta Básica 2: Quais filmes foram lançados em inglês?
% ?- filme_em_idioma(en, Titulo), write(Titulo), nl, fail ; true.

% Pergunta Básica 3: Quais filmes têm nota mínima de 8.0?
% ?- filme_com_nota_minima(8.0, Titulo, Nota, Votos), 
%    format('~w | Nota: ~w | Votos: ~w~n', [Titulo, Nota, Votos]), 
%    fail ; true.

% ========== CONSULTAS SOFISTICADAS (Agregação / Ordenação / Comparação) ==========

% Pergunta Sofisticada 1: Quantos filmes de drama foram lançados em 1995?
% ?- findall(T, filme(T,1995,_,drama,_,_,_,_), Lista), length(Lista, Total),
%    format('Total de dramas em 1995: ~w~n', [Total]).

% Pergunta Sofisticada 2: Qual foi o ano mais produtivo? (Agregação + Ordenação)
% ?- ano_mais_produtivo(Ano, Total),
%    format('Ano mais produtivo: ~w com ~w filmes~n', [Ano, Total]).

% Pergunta Sofisticada 3: Qual é o Top 10 dos filmes mais votados? (Ordenação + Limitação)
% ?- top_filmes_mais_votados(10, Lista),
%    format('Top 10 mais votados: ~w~n', [Lista]).

% Pergunta Sofisticada 4: Filmes acima da média de notas (Comparação com agregação)
% ?- filmes_acima_da_media(Titulo, Nota),
%    format('~w | Nota: ~w~n', [Titulo, Nota]),
%    fail ; true.

% Pergunta Sofisticada 5: Estatísticas de filmes por idioma (Agrupamento + Agregação)
% ?- filmes_por_idioma_com_media(Idioma, Total, MediaNotas),
%    format('Idioma: ~w | Total: ~w | Média: ~2f~n', [Idioma, Total, MediaNotas]),
%    fail ; true.