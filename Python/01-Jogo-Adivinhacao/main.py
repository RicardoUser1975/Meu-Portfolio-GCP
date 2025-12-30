import random

def jogar():
    print("=================================")
    print("Bem-vindo ao Jogo de Adivinhacao!")
    print("=================================")

    # 1. VARIAVEL: O computador escolhe um numero de 1 a 50
    numero_secreto = random.randint(1, 50)
    tentativas = 0
    ganhou = False

    # 2. LOOP: Enquanto nao ganhou, continue perguntando
    while not ganhou:
        tentativas = tentativas + 1
        chute_str = input(f"Tentativa {tentativas}. Digite um numero (1-50): ")
        
        # Converte o texto digitado para numero inteiro
        try:
            chute = int(chute_str)
        except:
            print("Por favor, digite apenas numeros!")
            continue

        # 3. CONDICIONAL: Verifica se acertou, ou se e maior/menor
        if chute == numero_secreto:
            print(f"PARABENS! Voce acertou em {tentativas} tentativas!")
            ganhou = True
        elif chute > numero_secreto:
            print("O numero secreto e MENOR...")
        else:
            print("O numero secreto e MAIOR...")

if __name__ == "__main__":
    jogar()
