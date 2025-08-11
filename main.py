
import MYTOOLS

# Imprime as constantes completas
print("Constante PI_INT (100 casas):", MYTOOLS.PI_INT)
print("Constante E_INT (100 casas):", MYTOOLS.E_INT)
print()

# Pergunta ao usuário quantas casas quer para pi
try:
    n_pi = int(input("Digite o número de casas decimais para π (1-99): "))
    print("π com", n_pi, "casas:", MYTOOLS.pi_real(n_pi))
except ValueError:
    print("Valor inválido para π!")

print()

# Pergunta ao usuário quantas casas quer para e
try:
    n_e = int(input("Digite o número de casas decimais para e (1-99): "))
    print("e com", n_e, "casas:", MYTOOLS.e_real(n_e))
except ValueError:
    print("Valor inválido para e!")
