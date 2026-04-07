# Baralho
# Varro cada um da esquerda para a direita 
# Para cada vejo onde enfio no lado esquerdo

'''
2 0 5 7 3 1 6 4
2               2 não faz nada
0 2             0 empurra 2
0 2 5           5 faz nada
0 2 5 7         7 faz nada
0 2 3 5 7       3 empurra 57
0 1 2 3 5 7     1 empurra 2357
0 1 2 3 5 6 7    6 empurra 7
0 1 2 3 4 5 6 7  4 empurra 567
'''


# Minha vez:
'''
7 5 0 1 2 3 6 4
7                7 não faz nada
5 7              5 empurra 7
0 5 7            0 empurra 57
0 1 5 7          1 empurra 57
0 1 2 5 7        2 empurra 57
0 1 2 3 5 7      3 empurra 57
0 1 2 3 5 6 7    6 empurra 7
0 1 2 3 4 5 6 7  4 empurra 567
'''
# Se eu tiver n elementos
# Vou gastar n passos para percorrer todos
