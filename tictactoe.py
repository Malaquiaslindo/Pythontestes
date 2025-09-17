from random import randrange

def display_board(board):
    print("+-------+-------+-------+")
    for row in range(3):
        print("|       |       |       |")
        print("|  ", board[row][0], "  |  ", board[row][1], "  |  ", board[row][2], "  |")
        print("|       |       |       |")
        print("+-------+-------+-------+")

def enter_move(board):
    while True:
        try:
            move = int(input("Digite seu movimento (1-9): "))
            if move < 1 or move > 9:
                print("Número inválido! Digite entre 1 e 9.")
                continue
                
            # Converter número para coordenadas
            row = (move - 1) // 3
            col = (move - 1) % 3
            
            if board[row][col] in ['X', 'O']:
                print("Essa posição já está ocupada! Escolha outra.")
                continue
                
            board[row][col] = 'O'
            break
            
        except ValueError:
            print("Por favor, digite um número válido!")

def make_list_of_free_fields(board):
    free_fields = []
    for row in range(3):
        for col in range(3):
            if board[row][col] not in ['X', 'O']:
                free_fields.append((row, col))
    return free_fields

def victory_for(board, sign):
    # Verificar linhas
    for row in range(3):
        if board[row][0] == board[row][1] == board[row][2] == sign:
            return True
    
    # Verificar colunas
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] == sign:
            return True
    
    # Verificar diagonais
    if board[0][0] == board[1][1] == board[2][2] == sign:
        return True
    if board[0][2] == board[1][1] == board[2][0] == sign:
        return True
    
    return False

def draw_move(board):
    free_fields = make_list_of_free_fields(board)
    if free_fields:
        # Escolher movimento aleatório
        move = free_fields[randrange(len(free_fields))]
        board[move[0]][move[1]] = 'X'

# Inicializar o tabuleiro com números
board = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# Primeiro movimento do computador (centro)
board[1][1] = 'X'

# Jogo principal
while True:
    display_board(board)
    
    # Verificar se o computador ganhou
    if victory_for(board, 'X'):
        print("O computador ganhou!")
        break
        
    # Verificar empate
    free_fields = make_list_of_free_fields(board)
    if not free_fields:
        print("Empate!")
        break
    
    # Movimento do usuário
    enter_move(board)
    display_board(board)
    
    # Verificar se o usuário ganhou
    if victory_for(board, 'O'):
        print("Você ganhou!")
        break
        
    # Verificar empate novamente
    free_fields = make_list_of_free_fields(board)
    if not free_fields:
        print("Empate!")
        break
    
    # Movimento do computador
    print("Vez do computador...")
    draw_move(board)

display_board(board)
print("Fim do jogo!")