# -*- coding: utf-8 -*-
# DESAFIO DA FASE 4: fazer seis rodadas e descobrir o que ainda está faltando.
# Rodar com: python desafio4.py

from mapa import mapa_romenia, heuristica_bucareste

def expandir(no, explorados):
    """Monta os vizinhos que ainda não foram explorados."""
    f_atual, g_atual, cidade_atual, caminho = no
    filhos = []
    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        if vizinho in explorados:
            continue
        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]
        filhos.append((novo_f, novo_g, vizinho, caminho + [vizinho]))
    return filhos

inicio = 'Arad'
fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
explorados = set()

# A diferença em relação à fase original é o range(1, 7): seis rodadas.

for rodada in range(1, 7):
    fronteira.sort(key=lambda no: no[0])
    no = fronteira.pop(0)
    cidade = no[2]
    explorados.add(cidade)
    print(f'Rodada {rodada}: {cidade} | f={no[0]} | g={no[1]}')
    if cidade == 'Bucharest':
        print('  Chegamos a Bucareste, mas este exemplo NÃO tem return ou break.')
    fronteira = fronteira + expandir(no, explorados)

print('\nCONCLUSÃO: falta testar o objetivo e encerrar a busca quando ele sair da fronteira.')
print('O for para porque pedimos só seis rodadas, não porque reconheceu a chegada.')
