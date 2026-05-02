% filepath: c:\Users\ezsan\Desktop\Enzo\Materias aula\ProjetoFinalMatDisc\prolog\regras.pl
:- use_module(library(lists)).

% Filtragens básicas
filme_do_genero(Genero, Titulo) :-
    filme(Titulo, _, _, Genero, _, _, _, _).

filme_em_idioma(Idioma, Titulo) :-
    filme(Titulo, _, Idioma, _, _, _, _, _).

filme_com_nota_minima(NotaMinima, Titulo, Nota, Votos) :-
    filme(Titulo, _, _, _, _, Nota, Votos, _),
    Nota >= NotaMinima.

% Agregações sofisticadas
quantidade_filmes_por_ano(Ano, Total) :-
    findall(Titulo, filme(Titulo, Ano, _, _, _, _, _, _), Lista),
    length(Lista, Total).

ano_mais_produtivo(Ano, Total) :-
    setof(Total-Ano, quantidade_filmes_por_ano(Ano, Total), Pares),
    reverse(Pares, [Total-Ano|_]).

filmes_acima_da_media(Titulo, Nota) :-
    findall(N, filme(_, _, _, _, _, N, _, _), Notas),
    sum_list(Notas, Soma),
    length(Notas, Qtd),
    Media is Soma / Qtd,
    filme(Titulo, _, _, _, _, Nota, _, _),
    Nota > Media.

top_filmes_mais_votados(Quantidade, Lista) :-
    integer(Quantidade),
    Quantidade > 0,
    setof(
        Votos-Titulo,
        Ano^Idioma^Genero^Duracao^Nota^Produtora^filme(Titulo, Ano, Idioma, Genero, Duracao, Nota, Votos, Produtora),
        Pares
    ),
    reverse(Pares, Ordenados),
    primeiros_n_elementos(Quantidade, Ordenados, TopPares),
    findall(Titulo-Votos, member(Votos-Titulo, TopPares), Lista).

primeiros_n_elementos(0, _, []) :- !.
primeiros_n_elementos(_, [], []).
primeiros_n_elementos(N, [H|T], [H|R]) :-
    N > 0,
    N1 is N - 1,
    primeiros_n_elementos(N1, T, R).

% Novas perguntas sofisticadas
filmes_por_idioma_com_media(Idioma, Total, MediaNotas) :-
    findall(Nota, filme(_, _, Idioma, _, _, Nota, _, _), Notas),
    length(Notas, Total),
    Total > 0,
    sum_list(Notas, Soma),
    MediaNotas is Soma / Total.

genero_mais_popular(Genero, Total) :-
    % obtém a lista única de generos presentes
    setof(G, T^A^L^D^N^V^P^(filme(T,A,L,G,D,N,V,P)), Generos),
    % para cada genero conta filmes
    findall(Count-G, (
        member(G, Generos),
        findall(T2, filme(T2, _, _, G, _, _, _, _), Lf),
        length(Lf, Count)
    ), Pares),
    % ordena por Count e retorna o maior
    keysort(Pares, Ordenados),
    reverse(Ordenados, [Total-Genero|_]).