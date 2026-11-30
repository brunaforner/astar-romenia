# astar-romenia
Projeto da disciplina IIA-008 - Inteligência Artificial I.
Busca A* de Arad até Bucareste, baseada no capítulo 3 de Russell e Norvig.
Aluna: Bruna Tamis Forner

## O que o programa faz
Compara as estradas entre as cidades da Romênia para encontrar uma rota de menor custo até Bucareste. Usa g (custo já percorrido), h (estimativa até o destino) e f = g + h.


## Como rodar
Deixe todos os arquivos `.py` na mesma pasta. No terminal, digite:
```bash
python a\_estrela.py
```
Se o Windows não reconhecer `python`, tente `py a\_estrela.py`.

## Resultado principal

Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
418 km em 4 estradas, como no material do professor.


## Fases
| Arquivo | Conteúdo |
|---|---|
| mapa.py | Cidades, estradas e distâncias estimadas |
| fase1_explorar.py | Como consultar os dados |
| fase2_caminhos.py | Como somar as distâncias de um caminho |
| fase3_fronteira.py | Como montar e ordenar a lista de opções |
| fase4_expandir.py | Como visitar cidades sem repetir as já exploradas |
| fase5_busca.py | A busca A* usando `while` |
| a_estrela.py | Programa final, com os resultados|


## Como testar 
```bash
python testes\_print.py
```
O resultado dos testes mostra `PASSOU` ou `REVISAR` para cada conferência.

## Desafios

Os arquivos `desafio1.py` até `desafio6.py` têm as atividades extras das fases. Para executar um deles, por exemplo:
```bash
python desafio1.py
```
O arquivo `GUIA\_PASSO\_A\_PASSO.txt` explica como fazer cada desafio e como salvar pelo Bloco de Notas.

## Referência

RUSSELL, S.; NORVIG, P. Inteligência Artificial. 3. ed. Rio de Janeiro: Elsevier, 2013. Capítulo 3.

