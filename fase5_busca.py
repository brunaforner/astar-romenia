# -*- coding: utf-8 -*-
# Aqui as repetições viram automáticas com o while.
# A busca vai escolher cidades até chegar em Bucareste ou ficar sem opções.
# Para executar: python fase5_busca.py

# PASSO 1: importar os dados que já usei nas outras fases.

from mapa import mapa_romenia, heuristica_bucareste


# PASSO 2: juntar as etapas anteriores em uma função de busca.

def busca_a_estrela(inicio, objetivo):
    """Procura um caminho com o menor custo e devolve o caminho e os km."""
    # Começo com uma única opção e nenhuma cidade explorada.
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
    explorados = set()

    # Enquanto ainda houver caminhos para tentar, continuo procurando.
    while fronteira:
        # Escolho a opção com menor f porque ela parece ser a melhor no momento.
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # Só confirmo a chegada quando a cidade sai da fronteira.

        if cidade_atual == objetivo:
            return caminho, g_atual

        # Se essa cidade já foi analisada, não preciso analisá-la de novo.

        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        # Olho as estradas disponíveis e acrescento novas opções na fronteira.

        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica_bucareste[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    # Se não sobrou nenhuma opção, não encontrei um caminho até o destino.
    return None, float('inf')


# PASSO 3: testar a busca saindo de Arad e indo até Bucareste.

caminho, custo = busca_a_estrela('Arad', 'Bucharest')
print('Caminho:', ' -> '.join(caminho))
print('Custo :', custo, 'km')
print('Passos :', len(caminho) - 1, 'estradas')

