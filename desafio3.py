# -*- coding: utf-8 -*-
# DESAFIOS DA FASE 3: expandir Sibiu e comparar duas formas de ordenar.
# Rode com: python desafio3.py

from mapa import mapa_romenia, heuristica_bucareste

# Começo com Arad, como no arquivo da Fase 3.

inicio = 'Arad'
fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]

# Primeiro crio os vizinhos de Arad.

no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no
for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_f = novo_g + heuristica_bucareste[vizinho]
    fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

# Depois escolho Sibiu, que tem o menor valor f nesse momento.

fronteira.sort(key=lambda no: no[0])
no_sibiu = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no_sibiu
print('Cidade escolhida depois de Arad:', cidade_atual)

# DESAFIO 1: acrescentar os vizinhos de Sibiu sem a lista de explorados.
# Por enquanto Arad pode aparecer de novo porque ainda não estamos bloqueando isso.

for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_f = novo_g + heuristica_bucareste[vizinho]
    fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

fronteira.sort(key=lambda no: no[0])
print('\nDESAFIO 1 - Fronteira ordenada por f:')
for f, g, cidade, caminho in fronteira:
    print(' ', cidade, ': f =', f, '| g =', g)
print('Arad reaparece porque ainda não usamos a lista de explorados.')

# DESAFIO 2: ordenar a mesma fronteira usando g, e não f.
# Uso sorted para criar uma cópia sem apagar a ordem do desafio anterior.

fronteira_por_g = sorted(fronteira, key=lambda no: no[1])
print('\nDESAFIO 2 - Fronteira ordenada por g:')
for f, g, cidade, caminho in fronteira_por_g:
    print(' ', cidade, ': g =', g)
print('Primeira cidade com menor g:', fronteira_por_g[0][2])
