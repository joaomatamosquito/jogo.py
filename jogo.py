import random # Importa o módulo random para escolher o número secreto

# 1. Definição do número secreto
# Você pode mudar o número para testar o programa.
# Usarei uma escolha aleatória para cada execução, mas você pode fixar um número.
numero_secreto = random.randint(1, 100) # Escolhe um número entre 1 e 100
MAX_TENTATIVAS = 5
acertou = False # Flag para rastrear se o jogador acertou

print("***********************************")
print("  Bem-vindo ao Jogo de Adivinhação!  ")
print("***********************************")
print(f"Tente adivinhar o número secreto (entre 1 e 100) em até {MAX_TENTATIVAS} tentativas.")

# 2. Laço 'for' para limitar as tentativas
# A variável 'tentativa' contará de 1 até MAX_TENTATIVAS
for tentativa in range(1, MAX_TENTATIVAS + 1):
    print(f"\n--- Tentativa {tentativa} de {MAX_TENTATIVAS} ---")

    # 3. Solicita o palpite do jogador e trata possível erro de entrada
    try:
        palpite = int(input("Digite o seu palpite: "))
    except ValueError:
        print("Entrada inválida. Por favor, digite um número inteiro.")
        continue # Pula para a próxima iteração do loop

    # 4. Estruturas condicionais para verificar o palpite e dar dicas
    if palpite == numero_secreto:
        # Se o jogador acertar
        print("\nParabéns! Você acertou o número secreto!")
        acertou = True
        break # Sai imediatamente do laço 'for'
    elif palpite < numero_secreto:
        # Se o palpite for menor
        print("Dica: O número secreto é MAIOR que o seu palpite.")
    else: # palpite > numero_secreto
        # Se o palpite for maior
        print("Dica: O número secreto é MENOR que o seu palpite.")

# 5. Verifica se o jogador perdeu (após o loop terminar sem 'break')
if not acertou:
    print("\n***********************************")
    print("      Que pena! Você perdeu.       ")
    print(f"O número secreto era: {numero_secreto}")
    print("***********************************")

# Fim do programa
