# -*- coding: utf-8 -*-
# DESAFIOS DA FASE 2: somar quilômetros e acompanhar g, h e f.
# Rodar com: python desafio2.py

from mapa import mapa_romenia, heuristica_bucareste

# Essa função faz a mesma conta que vimos na Fase 2.

def custo_da_estrada(origem, destino):
    for vizinho, custo in mapa_romenia[origem]:
        if vizinho == destino:
            return custo
    return None

def custo_do_caminho(caminho):
    total = 0
    for i in range(len(caminho) - 1):
        total = total + custo_da_estrada(caminho[i], caminho[i + 1])
    return total

# DESAFIO 1: criar a lista das cidades na ordem pedida e somar suas estradas.

caminho_longo = ['Arad', 'Timisoara', 'Lugoj', 'Mehadia',
                 'Drobeta', 'Craiova', 'Pitesti', 'Bucharest']
print('DESAFIO 1 - Caminho longo:')
print(' -> '.join(caminho_longo))
print('Custo total:', custo_do_caminho(caminho_longo), 'km')

# DESAFIO 2: mostrar f em cada cidade e descobrir onde passa de 418.
# g soma as estradas percorridas, h é a estimativa e f é g + h.

print('\nDESAFIO 2 - Valores de g, h e f:')
primeira_cidade_acima = None
for i in range(len(caminho_longo)):
    cidade = caminho_longo[i]
    g = custo_do_caminho(caminho_longo[:i + 1])
    h = heuristica_bucareste[cidade]
    f = g + h
    print(f'{cidade:<15} g={g:<3} h={h:<3} f={f}')
    if f > 418 and primeira_cidade_acima is None:
        primeira_cidade_acima = cidade
print('Primeira cidade com f maior que 418:', primeira_cidade_acima)