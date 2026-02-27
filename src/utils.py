import os

def log_and_pause(message: str):
    """
    Exibe uma mensagem de log formatada e pausa a execução do programa
    aguardando a interação do usuário.
    """

    print(f"\n[LOG] {message}")
    print("-------------------------")
    input("Pressione [ENTER] para prosseguir para a próxima etapa...")
    # Limpa o terminal para o próximo bloco
    os.system('cls' if os.name == 'nt' else 'clear')
