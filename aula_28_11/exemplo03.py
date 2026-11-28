def exibir_menu ():
    print("\n---SISTEMA DE CADASTRO---")
    print("1 - CADASTRAR")
    print("2 - LISTAR")
    print("3 - BUSCAR POR NOME")
    print("4 - ALTERAR")
    print("5 - EXCLUIR")
    print("\n0 - SAIR")

def cadastrar (vetor):
    print("\n--NOVO CADASTRO --")
    nome = input("Nome: ").strip()
    idade = int(input("Digite a idade: "))
    salario = float(input("Digite o salario: "))

    pessoa = {
        "nome": nome,
        "idade": idade,
        "salario": salario,
    }

    vetor.append(pessoa)
    print(f"{nome} cadastrado(a) com sucesso !")

def listar(vetor):
    print("\n --LISTA DE DADOS --")
    if not vetor:
        print("\n Vetor Vazio !!!")
        return

    for i, pessoa in enumerate(vetor):
        print(f"ID: {i} NOME: {pessoa['nome']} a idade: {pessoa['idade']}")

def pesquisar(vetor):
    print("\n --PESQUISAR DADOS --")
    busca = input("Digite o nome para a busca: ").strip().lower()
    achei = False

    for i, pessoa in enumerate(vetor):
        if busca in pessoa ["nome"].lower():
            print(f"ID: {i} NOME: {pessoa['nome']} a idade: {pessoa['idade']}")
            achei = True

    if not achei:
        print("\nNenhuma pessoa encontrada !!")

def main():

    cadastros = []

    while True:
        exibir_menu()
        op = input("Esolha uma opção: ")
        if op == "1":
            cadastrar(cadastros)
        elif op == "2":
            listar(cadastros)
        elif op == "3":
            pesquisar(cadastros)
        elif op == "0":
            print("Sair do Programa !!")
            break
        else:
            print("Opção Invalida !!")

if __name__ == "__main__":
    main()

