import tkinter as tk

class Pessoa:
    def __init__(self, nome, idade, salario):
        self.nome = nome
        self.idade = idade
        self.salario = salario

    def exibirdados(self):
        return f"Instância Pessoa-> nome: {self.nome}, salario: R$ {self.salario}"

def salvar():
        nome = campo_nome.get()
        idade = campo_idade.get()
        salario = campo_salario.get()

        nova_pessoa = Pessoa(nome, idade, salario)
        print(nova_pessoa.exibirdados())

##CRIAÇÃO DA JANELA
janela = tk.Tk()
janela.title("Cadastrar Pessoa ")
janela.geometry("300x300")

tk.Label(janela, text="Nome da pessoa: ").pack(pady=(10, 0))
campo_nome = tk.Entry(janela)
campo_nome.pack()

tk.Label(janela, text="Idade da pessoa: ").pack(pady=(10, 0))
campo_idade = tk.Entry(janela)
campo_idade.pack()

tk.Label(janela, text="Salario da pessoa: ").pack(pady=(10,0))
campo_salario = tk.Entry(janela)
campo_salario.pack()

tk.Button(janela, text="Salvar", command=salvar).pack(pady=(20, 0))

janela.mainloop()