# -*- coding: utf-8 -*-

# Nesta fase vou colocar a parte de criar vizinhos dentro de uma função.
# Também vou guardar as cidades já visitadas para não ficar voltando nelas.
# Para executar: python fase4_expandir.py

# PASSO 1: trazer o mapa e a estimativa das cidades.

from mapa import mapa_romenia, heuristica_bucareste


# PASSO 2: fazer uma função só para mostrar as opções da fronteira.

def mostrar_fronteira(fronteira):
    """Imprime cada nó da fronteira como Cidade(f=...)."""
    partes = []
    for f, g, cidade, caminho in fronteira:
        partes.append(f'{cidade}(f={f})')
    print(' fronteira:', ', '.join(partes))


# PASSO 3: criar os vizinhos de uma cidade sem repetir as já exploradas.

def expandir(no, explorados):
    """Devolve a lista de nós filhos, pulando cidades já exploradas."""
    f_atual, g_atual, cidade_atual, caminho = no
    filhos = []
    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        if vizinho in explorados:
            continue
        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]
        filhos.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return filhos


# PASSO 4: começar em Arad e deixar a lista de explorados vazia.

inicio = 'Arad'
fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
explorados = set()

# PASSO 5: repetir o processo três vezes para entender como a busca anda.
# Ordeno pelo f, tiro o melhor, marco a cidade e coloco os vizinhos na lista.


for rodada in [1, 2, 3]:
    fronteira.sort(key=lambda no: no[0])
    no = fronteira.pop(0)
    cidade = no[2]
    explorados.add(cidade)
    print(f'Rodada {rodada}: expandindo {cidade} (f={no[0]}, g={no[1]})')
    fronteira = fronteira + expandir(no, explorados)
    mostrar_fronteira(fronteira)
    print(' explorados:', sorted(explorados))
    print()


