#print("me diga um numero qualquer")
#numero = int(input())
#if numero % 2 == 0:
#    print("numero par")
#else:
#    print("numero impar") 
#for i in range(1, 11):
#    if  i % 2 == 1 and i > 3:
#        print(i)
    

#print("quero fazer algo difente")
#plista= [1,2,3,4,50]
#SE EU ESCREVER O "del" junto com o nome da lista ele apaga do armazenamento por exemplo--------------del plista
#print(plista)
#print(len(plista))
#my_list = []  # Criando uma lista vazia.
 
#for i in range(5):
#    my_list.insert(0, i + 1)
 
#print(my_list)
#print("escreva um numero")
#j = int(input())

#    print("meu numero é maior que ",j)
 #   j = j- 1 
  #  print("abaixou,agora é menor ")


#lst = [5, 3, 1, 2, 4]
#print(lst)
#lst.sort()
#print(lst)  # outputs: [1, 2, 3, 4, 5]
'''
list_1 = [1]
list_2 = list_1 [:]
my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
unique_list = list(set(my_list))

print("A lista com os elementos exclusivos aqui:")
print(unique_list)
'''
# set serve para retirar as duplicatas
#sort serve para ordenar da forma mais rapida possivel 
''' EMPTY = "*"

# Criar tabuleiro 8x8 com *
board = [[EMPTY for _ in range(8)] for _ in range(8)]

# Colocar PEÇAS PRETAS (linha 0)
board[0] = ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"]  # Peças pretas
board[1] = ["♟"] * 8  # Peões pretos

# Colocar PEÇAS BRANCAS (linha 6-7)
board[6] = ["♙"] * 8  # Peões brancos
board[7] = ["♖", "♘", "♗", "♕", "♔", "♗", "♘", "♖"]  # Peças brancas

# Mostrar tabuleiro com coordenadas
print("   a b c d e f g h")
print("  +-----------------+")

for i, linha in enumerate(board):
    print(f"{8-i} | {' '.join(linha)} | {8-i}")

print("  +-----------------+")
print("   a b c d e f g h") '''


'''i = 0 
while i<=5:
    i+=1
    if i % 2 == 0 :
        break
    print("*")'''


'''for i in range (1):
    print("#")
else:
    print("#")'''


'''def test():
    print(" teste 1")
    print(" teste 2")
    print(" teste 3")
    print(" teste 4")
    print(" teste 5")
    print(" teste 6")
    print(" teste 7")

test()'''

'''
def message(number):
    print("Digite um número:", number)
 
number = 1234
message(1)
print(number)'''


'''
def my_function(a, b, c):
    print(a, b, c)
 
my_function(1, 2, 3)
 '''
'''def happy_new_year(wishes = True):
    print("Três...")
    print("Duas...")
    print("Uma...")
    if not wishes:
        return
 
    print("Feliz Ano Novo!")
 
happy_new_year()'''

'''def boring_function():
    print("'Modo de tédio' ON.")
    return 123

print("Esta lição é interessante!")
boring_function()
print("Essa aula é chata...")'''
