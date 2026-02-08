def torre():
    print("A Torre se move em linhas retas (horizontal e vertical).")

def bispo():
    print("O Bispo se move na diagonal.")

def cavalo():
    print("O Cavalo se move em 'L'.")

def rainha():
    print("A Rainha se move em linhas retas e diagonais.")

def rei():
    print("O Rei se move uma casa em qualquer direção.")

def peao():
    print("O Peão se move para frente, uma casa por vez.")

print("Escolha uma peça:")
print("1 - Torre")
print("2 - Bispo")
print("3 - Cavalo")
print("4 - Rainha")
print("5 - Rei")
print("6 - Peão")

opcao = int(input("Digite o número: "))

if opcao == 1:
    torre()
elif opcao == 2:
    bispo()
elif opcao == 3:
    cavalo()
elif opcao == 4:
    rainha()
elif opcao == 5:
    rei()
elif opcao == 6:
    peao()
else:
    print("Opção inválida")
