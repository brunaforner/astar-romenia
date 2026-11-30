# -*- coding: utf-8 -*-
# Nesta fase eu vou conhecer os dados do mapa, sem procurar um caminho ainda.
# Para testar no terminal: python fase1_explorar.py

# PASSO 1: pegar os dois dicionários que foram criados no mapa.py

from mapa import mapa_romenia, heuristica_bucareste


# PASSO 2: contar as cidades e ver se todas têm um valor de distância estimado.

print('Quantidade de cidades no mapa:', len(mapa_romenia))
print('Quantidade de valores de h(n):', len(heuristica_bucareste))

# PASSO 3: olhar as estradas ligadas a Arad e conferir que elas ficam em uma lista.

vizinhos_arad = mapa_romenia['Arad']
print()
print('Vizinhos de Arad:', vizinhos_arad)
print('Tipo do valor:', type(vizinhos_arad))

# PASSO 4: pegar só a primeira estrada da lista de Arad.
# A posição 0 é o nome da cidade vizinha e a posição 1 é o valor em km.

primeira = vizinhos_arad[0]
print()
print('Primeira estrada que sai de Arad:', primeira)
print(' posição [0] -> cidade vizinha:', primeira[0])
print(' posição [1] -> custo em km :', primeira[1])


# PASSO 5: usar for para mostrar cada saída possível de Arad.
# A cada volta, o Python separa o nome do vizinho e a distância da estrada.

print()
print('Estradas que saem de Arad:')
for vizinho, custo in mapa_romenia['Arad']:
    print(' Arad ->', vizinho, '=', custo, 'km')


# PASSO 6: passar por todas as cidades para contar quantas estradas cada uma tem.

print()
print('Número de estradas de cada cidade:')
for cidade in mapa_romenia:
    quantidade = len(mapa_romenia[cidade])
    print(f' {cidade:<15} {quantidade} estrada(s)')


# PASSO 7: mostrar a estimativa para Bucareste.
# Aqui comparo o custo real da estrada com a distância estimada que falta.

print()
print('h(Arad) =', heuristica_bucareste['Arad'], 'km em linha reta até Bucareste')
print('Para cada vizinho de Arad: custo da estrada e h(vizinho)')
for vizinho, custo in mapa_romenia['Arad']:
    h = heuristica_bucareste[vizinho]
    print(f' {vizinho:<10} estrada = {custo:>3} km h = {h:>3} km')
