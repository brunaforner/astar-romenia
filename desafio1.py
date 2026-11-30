# -*- coding: utf-8 -*-
# DESAFIOS DA FASE 1: aprender a consultar o mapa e a heurística.
# Rodar com: python desafio1.py

from mapa import mapa_romenia, heuristica_bucareste

# DESAFIO 1: mostrar quem tem apenas uma estrada ligada à cidade.

print('DESAFIO 1 - Cidades com exatamente uma estrada:')
for cidade in mapa_romenia:
    if len(mapa_romenia[cidade]) == 1:
        print(' ', cidade)

# DESAFIO 2: mostrar as cidades cuja distância estimada é menor que 200 km.

print('\nDESAFIO 2 - Cidades com h(n) menor que 200 km:')
for cidade in heuristica_bucareste:
    h = heuristica_bucareste[cidade]
    if h < 200:
        print(' ', cidade, '-', h, 'km')

# DESAFIO 3: descobrir o maior valor de estrada guardado no mapa.
# A estrada aparece em dois sentidos, mas o resultado é o mesmo.

maior_custo = 0
origem_maior = ''
destino_maior = ''
for origem in mapa_romenia:
    for destino, custo in mapa_romenia[origem]:
        if custo > maior_custo:
            maior_custo = custo
            origem_maior = origem
            destino_maior = destino
print('\nDESAFIO 3 - Estrada mais longa:')
print(origem_maior, '->', destino_maior, '=', maior_custo, 'km')