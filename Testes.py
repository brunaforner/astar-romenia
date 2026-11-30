# -*- coding: utf-8 -*-
# TESTES SIMPLES: uso print para comparar o resultado com o valor esperado.
# Se aparecer PASSOU, aquela conferência deu certo. Se aparecer REVISAR, algo mudou.
# Rodar com: python testes_print.py

from mapa import mapa_romenia, heuristica_bucareste
from a_estrela import busca_a_estrela

resultados = []

def testar(nome, obtido, esperado):
    certo = obtido == esperado
    resultados.append(certo)
    situacao = 'PASSOU' if certo else 'REVISAR'
    print(f'{nome}: esperado={esperado} | obtido={obtido} -> {situacao}')

def custo_de_uma_rota(cidades):
    # Somo os quilômetros de cada par de cidades que vem uma depois da outra.
    total = 0
    for i in range(len(cidades) - 1):
        origem = cidades[i]
        destino = cidades[i + 1]
        for vizinho, custo in mapa_romenia[origem]:
            if vizinho == destino:
                total = total + custo
                break
    return total

print('=== TESTES DOS DADOS DO MAPA ===')
testar('Total de cidades', len(mapa_romenia), 20)
testar('Total de estimativas h', len(heuristica_bucareste), 20)
testar('Mesmas cidades nos dois dicionários', set(mapa_romenia) == set(heuristica_bucareste), True)
testar('Quantidade de estradas em Arad', len(mapa_romenia['Arad']), 3)
testar('Quantidade de estradas em Giurgiu', len(mapa_romenia['Giurgiu']), 1)
testar('h de Bucharest', heuristica_bucareste['Bucharest'], 0)
testar('Maior distância de estrada', max(c for vizinhos in mapa_romenia.values() for _, c in vizinhos), 211)

# Confiro se as estradas existem nos dois sentidos com a mesma quilometragem.

dois_sentidos = True
for cidade, estradas in mapa_romenia.items():
    for vizinho, custo in estradas:
        if (cidade, custo) not in mapa_romenia[vizinho]:
            dois_sentidos = False
testar('Estradas iguais nos dois sentidos', dois_sentidos, True)

print('\n=== TESTES DE CUSTO ===')
testar('Rota por Fagaras', custo_de_uma_rota(['Arad', 'Sibiu', 'Fagaras', 'Bucharest']), 450)
testar('Rota por Pitesti', custo_de_uma_rota(['Arad', 'Sibiu', 'Rimnicu Vilcea', 'Pitesti', 'Bucharest']), 418)

print('\n=== TESTES DA BUSCA A* ===')
caminho, custo = busca_a_estrela('Arad', 'Bucharest', mapa_romenia,
                                heuristica_bucareste, mostrar=False)
testar('A* sai de Arad e custa', custo, 418)
testar('A* usa quantas estradas', len(caminho) - 1, 4)
testar('Caminho certo', caminho, ['Arad', 'Sibiu', 'Rimnicu Vilcea', 'Pitesti', 'Bucharest'])

for origem, esperado in [('Timisoara', 536), ('Oradea', 429),
                         ('Craiova', 239), ('Iasi', 319), ('Eforie', 269)]:
    rota, custo = busca_a_estrela(origem, 'Bucharest', mapa_romenia,
                                 heuristica_bucareste, mostrar=False)
    testar('Custo desde ' + origem, custo, esperado)

rota, custo = busca_a_estrela('Bucharest', 'Bucharest', mapa_romenia,
                             heuristica_bucareste, mostrar=False)
testar('Quando início e fim são iguais', custo, 0)
testar('Caminho com início e fim iguais', rota, ['Bucharest'])

print('\nRESUMO:', sum(resultados), 'de', len(resultados), 'testes passaram.')
