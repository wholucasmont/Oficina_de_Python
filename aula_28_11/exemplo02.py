numeros = []

numeros.append(50)    #adicionando elementos
numeros.append(70)
numeros.append(100)
numeros.append(150)

print("Lista inicial: ", numeros)

busca = 100
if busca in numeros:
    posicao = numeros.index(busca)
    print(f"O numero {busca} esta na {posicao+1}a. posição")

numeros[posicao] = 500
print("Lista inicial: ", numeros)

numeros.remove(100)

print("Lista final: ", numeros)

