# -*- coding: utf-8 -*-
# Agora vou montar a lista de opções que o A* ainda pode visitar.
# Essa lista se chama fronteira e o programa escolhe o menor valor de f.
# Para executar: python fase3_fronteira.py

# PASSO 1: importar o mapa e a estimativa de distância até Bucareste.

from mapa import mapa_romenia, heuristica_bucareste

# PASSO 2: criar o primeiro nó da busca.
# Cada nó tem: (f, g, cidade, caminho). Assim guardo as contas e a rota.

inicio = 'Arad'
g = 0
h = heuristica_bucareste[inicio]
no_inicial = (g + h, g, inicio, [inicio])

fronteira = [no_inicial]
print('Fronteira no começo:', fronteira)


# PASSO 3: tirar o primeiro nó para ver o que ele guarda.
# O pop(0) retira o item da posição zero da lista.


no = fronteira.pop(0)
f_atual, g_atual, cidade_atual, caminho = no
print()
print('Nó retirado:', no)
print(' f =', f_atual, '| g =', g_atual, '| cidade =', cidade_atual,
     '| caminho =', caminho)
print('Fronteira agora:', fronteira)


# PASSO 4: olhar quem é vizinho de Arad e criar uma opção para cada estrada.
# Em cada opção, atualizo quanto já andei, quanto falta e a lista de cidades.


for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_h = heuristica_bucareste[vizinho]
    novo_f = novo_g + novo_h
    novo_caminho = caminho + [vizinho]
    fronteira.append((novo_f, novo_g, vizinho, novo_caminho))

print()
print('Fronteira depois de expandir Arad (ordem de inserção):')
for item in fronteira:
    print(' ', item)


# PASSO 5: colocar primeiro a opção com o menor f.
# O no[0] é o f porque ele foi guardado na primeira posição da tupla.


fronteira.sort(key=lambda no: no[0])
print()
print('Fronteira ordenada pelo f (posição 0 da tupla):')
for item in fronteira:
    print(' ', item)


# PASSO 6: escolher qual cidade seria visitada a seguir.


proximo = fronteira.pop(0)
print()
print('Próximo nó a expandir:', proximo[2], 'com f =', proximo[0])

