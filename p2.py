x = 5
print("Escreva um número que você acha que seja maior que o meu: ")

while True:  # Loop infinito que só para com break
    teste = int(input())
    
    if teste > x:
        print("Você ganhou!")
        break
    elif teste == x:
        print("Ta me copiando é?")
        print("Tente um número maior: ")
    else:
        print("Aumenta o número ai meu patrão, to ganhando facil")
        print("Tente novamente: ")