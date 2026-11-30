# -*- coding: utf-8 -*-
# DESAFIOS DA FASE 6: comparar h normal com h igual a zero e contar rodadas.
# Rodar com: python desafio6.py

from mapa import mapa_romenia, heuristica_bucareste

# Esta função é uma cópia simplificada da busca final, só para contar iterações.
# Devolvo três resultados: o caminho, os km e quantas vezes retirei um nó.

def busca_contando(inicio, objetivo, grafo, heuristica):
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracoes = 0

    while fronteira:
        iteracoes = iteracoes + 1
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)
        if cidade_atual == objetivo:
            return caminho, g_atual, iteracoes
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)
        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return None, float('inf'), iteracoes

# DESAFIO 1: deixar todas as estimativas h iguais a zero.

h_zero = {cidade: 0 for cidade in mapa_romenia}

# DESAFIO 3: comparar a contagem de rodadas com h normal e com h zero.

normal_caminho, normal_custo, normal_rodadas = busca_contando(
    'Arad', 'Bucharest', mapa_romenia, heuristica_bucareste)
zero_caminho, zero_custo, zero_rodadas = busca_contando(
    'Arad', 'Bucharest', mapa_romenia, h_zero)
print('DESAFIOS 1 e 3 - Comparação das buscas:')
print('Heurística normal:', normal_custo, 'km | iterações:', normal_rodadas)
print('Heurística zerada:', zero_custo, 'km | iterações:', zero_rodadas)
print('As duas chegam ao mesmo custo, mas a heurística normal precisa analisar menos opções.')

# DESAFIO 2: fazer a busca começando em outras três cidades.

print('\nDESAFIO 2 - Outras cidades de partida:')
for origem in ['Lugoj', 'Mehadia', 'Eforie']:
    caminho, custo, rodadas = busca_contando(
        origem, 'Bucharest', mapa_romenia, heuristica_bucareste)
    print(origem, '-> Bucharest:', custo, 'km |', ' -> '.join(caminho))