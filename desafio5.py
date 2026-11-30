# -*- coding: utf-8 -*-
# DESAFIOS DA FASE 5: comparar o A* com dois experimentos que dão 450 km.
# Rodar com: python desafio5.py

from mapa import mapa_romenia, heuristica_bucareste
from a_estrela import busca_a_estrela

# Criei esta função separada para experimentar sem alterar a fase 5 original.

def busca_experimental(inicio, objetivo, somente_h=False, parar_ao_gerar=False):
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    while fronteira:
        # No primeiro desafio ordeno só pela distância estimada que falta (h).
        if somente_h:
            fronteira.sort(key=lambda no: heuristica_bucareste[no[2]])
        else:
            fronteira.sort(key=lambda no: no[0])

        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)
        if cidade_atual == objetivo:
            return caminho, g_atual
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]

                # No segundo desafio paro quando ENCONTRO o destino como vizinho.
                # Isso pode parar cedo demais, antes de comparar outras rotas.
                if parar_ao_gerar and vizinho == objetivo:
                    return caminho + [vizinho], novo_g
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return None, float('inf')

# Referência: o A* correto escolhe o menor f e devolve 418 km.

caminho, custo = busca_a_estrela('Arad', 'Bucharest', mapa_romenia,
                                heuristica_bucareste, mostrar=False)
print('A* correto:', custo, 'km |', ' -> '.join(caminho))

# DESAFIO 1: escolher só h faz a busca gulosa.

caminho, custo = busca_experimental('Arad', 'Bucharest', somente_h=True)
print('Busca gulosa:', custo, 'km |', ' -> '.join(caminho))

# DESAFIO 2: encerrar quando o destino aparece como vizinho também é cedo demais.

caminho, custo = busca_experimental('Arad', 'Bucharest', parar_ao_gerar=True)
print('Teste de parada antecipada:', custo, 'km |', ' -> '.join(caminho))
print('Explicação: a rota por Fagaras chega a 450 km antes de a busca comparar Pitesti (418 km).')
