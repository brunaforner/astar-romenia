# -*- coding: utf-8 -*-
# Este é o programa final da busca A*, juntando o que aprendi nas outras fases.
# Para executar: python a_estrela.py

# A ideia é escolher o caminho que parece ter o menor custo até Bucareste.
# g(n) é quanto já andei de verdade, somando as estradas.
# h(n) é a distância estimada que falta até Bucareste.
# f(n) é a soma g(n) + h(n), usada para escolher a próxima opção.

# PASSO 1: pegar o mapa e os valores da estimativa.

from mapa import mapa_romenia, heuristica_bucareste

# PASSO 2: deixar a lista de opções da busca mais fácil de enxergar.

def resumo_fronteira(fronteira):
    """Monta um texto com as cidades e o valor f de cada uma."""
    return ', '.join(f'{cidade}({f})' for f, g, cidade, caminho in fronteira)

# PASSO 3: procurar o melhor caminho usando o mapa e a estimativa recebidos.

def busca_a_estrela(inicio, objetivo, grafo, heuristica, mostrar=True):
    """Procura a rota com menor custo, devolvendo o caminho e os quilômetros.

    Cada opção guarda (f, g, cidade, caminho). O f fica primeiro para
    facilitar quando eu organizar a lista das próximas cidades.
    """
    # No começo, só existe uma opção: a cidade inicial.
    fronteira = [(heuristica[inicio], 0, inicio, [inicio])]
    explorados = set()
    iteracao = 0

    # Esse parâmetro serve para mostrar os passos ou só calcular o resultado.
    if mostrar:
        print(f'--- Busca A* de {inicio} para {objetivo} ---')

    # Vou continuar enquanto existir uma cidade para analisar.
    while fronteira:
        iteracao = iteracao + 1
        fronteira.sort(key=lambda no: no[0])
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # Mostro as contas do ponto que escolhi nesta volta.
        if mostrar:
            print(f'{iteracao}. Expandindo: {cidade_atual} | '
                  f'g(n)={g_atual}, h(n)={heuristica[cidade_atual]} '
                  f'-> f(n)={f_atual}')

        # Se tirei o destino da fronteira, terminei e devolvo a resposta.
        if cidade_atual == objetivo:
            return caminho, g_atual

        # Se já analisei essa cidade, passo para a próxima opção.
        if cidade_atual in explorados:
            continue
        explorados.add(cidade_atual)

        # A partir da cidade atual, crio novas opções para seus vizinhos.
        for vizinho, custo_estrada in grafo.get(cidade_atual, []):
            if vizinho not in explorados:
                novo_g = g_atual + custo_estrada
                novo_f = novo_g + heuristica[vizinho]
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

        # Depois de criar os vizinhos, mostro o que ainda falta analisar.
        if mostrar:
            fronteira.sort(key=lambda no: no[0])
            print(' fronteira:', resumo_fronteira(fronteira))

    # Se a lista acabou sem chegar ao objetivo, não achei um caminho.
    return None, float('inf')

# PASSO 4: executar o exemplo do professor e mostrar o resultado.

def main():
    caminho, custo = busca_a_estrela('Arad', 'Bucharest',
                                    mapa_romenia, heuristica_bucareste)
    print()
    print('--- Resultado ---')
    if caminho:
        print('Caminho encontrado:', ' -> '.join(caminho))
        print(f'Custo real total: {custo} km em {len(caminho) - 1} passos')
    else:
        print('Não foi possível encontrar um caminho.')

    # Esse teste confirma se a resposta continua igual à do material: 418 km.
    # Também confiro se a rota usa quatro estradas.
    if caminho and custo == 418 and len(caminho) - 1 == 4:
        print('Conferido: igual ao livro (418 km, 4 passos).')
    else:
        print('ATENÇÃO: o livro espera 418 km em 4 passos. Revise o código.')

    # Faço a mesma busca saindo de outras cidades, sem mostrar todos os passos.
    print()
    print('--- Outras origens (sem rastro) ---')
    for origem in ['Timisoara', 'Oradea', 'Craiova', 'Iasi']:
        caminho, custo = busca_a_estrela(origem, 'Bucharest', mapa_romenia,
                                        heuristica_bucareste, mostrar=False)
        if caminho:
            print(f'{origem:<10} {custo:>4} km ', ' -> '.join(caminho))
        else:
            print(f'{origem:<10} sem caminho até Bucareste')


# PASSO 5: iniciar o programa só quando eu executar este arquivo diretamente.
# Assim outro arquivo pode importar a função sem rodar o exemplo inteiro.

if __name__ == '__main__':
    main()
