# Algoritimo de seleção
# Tambem percorro todos da esquerda para a direita
# Vejo o menor da posição até o fim
# Troco a atual com o  menor de todos

'''
2 0 5 7 3 1 6 4

0 2 5 7 3 1 6 4  troco 0 com 2
0 1 5 7 3 2 6 4   troco 1 com 2
0 1 2 7 3 5 6 4   troco 2 com 5
0 1 2 3 7 5 6 4    troco 3 com 7
0 1 2 3 4 5 6 7    troco 4 com 7
0 1 2 3 4 5 6 7    troco 5 com 5
0 1 2 3 4 5 6 7     troco 6 com 6
0 1 2 3 4 5 6 7     7 não muda, é o ultimo
'''
'''
7 5 0 1 2 3 6 4

0 5 7 1 2 3 6 4     troca 0 com 7
0 1 7 5 2 3 6 4     troco 1 com 5
0 1 2 5 7 3 6 4     troco 2 com 7
0 1 2 3 7 5 6 4     troco 3 com 5
0 1 2 3 4 5 6 7     troco 4 com 7
0 1 2 3 4 5 6 7     troco 5 com 5
0 1 2 3 4 5 6 7     troco 6 com 6
0 1 2 3 4 5 6 7     7 não muda, é o ultimo
'''

# Seleção tambem é n**2 porém é pior que o inserção.