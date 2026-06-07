import tkinter as tk
from tkinter import messagebox
import json



def gravar():
    registro = {
        "id": tkeid.get(),
        "nome": tkeNome.get(),
        "idade": int(tkeIdade.get()),
        "email": tkeemail.get()
    }

    try:
        with open("registro.json", "r", encoding="utf-8") as arquivo:
            registros = json.load(arquivo)
    except:
        registros = []

    registros.append(registro)

    with open("registro.json", "w", encoding="utf-8") as arquivo:
        json.dump(registros, arquivo, indent=4, ensure_ascii=False)

    messagebox.showinfo("Sucesso!!!", "Registro salvo com sucesso!")

    tkeid.delete(0, 'end')
    tkeNome.delete(0, 'end')
    tkeIdade.delete(0, 'end')
    tkeemail.delete(0, 'end')

    carregar_lista()
    tkeid.focus()


def pesquisar():
    try:
        with open("registro.json", "r", encoding="utf-8") as arquivo:
            registros = json.load(arquivo)

            pesquisar = tkePesquisa.get()
            for registro in registros:
                if (
                    pesquisar == str(registro["id"]) or
                    pesquisar == registro["nome"] or
                    pesquisar == str(registro["idade"]) or
                    pesquisar == registro["email"]
                ):
                    tkeid.delete(0, 'end')
                    tkeNome.delete(0, 'end')
                    tkeIdade.delete(0, 'end')
                    tkeemail.delete(0, 'end')

                    tkeid.insert(0, registro["id"])
                    tkeNome.insert(0, registro["nome"])
                    tkeIdade.insert(0, registro["idade"])
                    tkeemail.insert(0, registro["email"])

                    return
            messagebox.showwarning("Erro!!", "Cadastro não encontrado!")
    
    except:
        messagebox.showerror("Erro!!", "Cadastro não encontrado!")
    tkeid.focus()


def atualizar():
    try:
        with open("registro.json", "r", encoding="utf-8") as arquivo:
            registros = json.load(arquivo)

        for registro in registros:

            if registro["id"] == tkeid.get():

                registro["nome"] = tkeNome.get()
                registro["idade"] = int(tkeIdade.get())
                registro["email"] = tkeemail.get()

                break

        with open("registro.json", "w", encoding="utf-8") as arquivo:
            json.dump(registros, arquivo, indent=4, ensure_ascii=False)

        messagebox.showinfo("Sucesso!", "Registro atualizado!")
        tkeid.delete(0, 'end')
        tkeNome.delete(0, 'end')
        tkeIdade.delete(0, 'end')
        tkeemail.delete(0, 'end')
        tkePesquisa.delete(0, 'end')

    except:
        messagebox.showerror("Erro", "Erro ao atualizar!")

    carregar_lista()
    tkeid.focus()

def deletar():
    try:
        with open("registro.json", "r", encoding="utf-8") as arquivo:
            registros = json.load(arquivo)

        for registro in registros:
            if registro["id"] == tkeid.get():
                registros.remove(registro)
                break

        with open("registro.json", "w", encoding="utf-8") as arquivo:
            json.dump(registros, arquivo, indent=4, ensure_ascii=False)

        messagebox.showinfo("Sucesso!", "Registro deletado!")
        tkeid.delete(0, 'end')
        tkeNome.delete(0, 'end')
        tkeIdade.delete(0, 'end')
        tkeemail.delete(0, 'end')
        tkePesquisa.delete(0, 'end')

    except:
        messagebox.showerror("Erro!!", "Erro ao deletar o registro")

    carregar_lista()
    tkeid.focus()

def carregar_lista():
    listbox.delete(0, tk.END)

    try:
        with open("registro.json", "r", encoding="utf-8") as arquivo:
            registros = json.load(arquivo)

        for registro in registros:
            texto = (
                f"ID: {registro["id"]} | "
                f"NOME: {registro["nome"]} | "
                f"IDADE: {registro["idade"]} | "
                f"EMAIL: {registro["email"]} | "
            )
            listbox.insert(tk.END, texto)
    except:
        pass
    tkeid.focus()

tela = tk.Tk()
tela.geometry("400x490")

tela.title("Cadastrar Aluno")
lblid = tk.Label(tela, text="Id:")
lblid.pack()

tkeid = tk.Entry(tela)
tkeid.pack()

lblNome = tk.Label(tela, text="Nome:", )
lblNome.pack()

tkeNome = tk.Entry(tela)
tkeNome.pack()

lblIdade = tk.Label(tela, text="Idade:")
lblIdade.pack()

tkeIdade = tk.Entry(tela)
tkeIdade.pack()

lblemail = tk.Label(tela, text="email:")
lblemail.pack()

tkeemail = tk.Entry(tela)
tkeemail.pack()

btnGravar = tk.Button(tela,text="Gravar", command=gravar, bg="blue", fg="white")
btnGravar.pack()

btnAtualizar = tk.Button(tela, text="Atualizar", command=atualizar, bg="green")
btnAtualizar.pack()

btnDeletar = tk.Button(tela, text="Deletar", command=deletar, bg="red")
btnDeletar.pack()

lblPesquisa = tk.Label(tela, text="Pesquisar:")
lblPesquisa.pack()

btnPesquisar = tk.Button(tela, text="Pesquisar", command=pesquisar, bg="yellow")
btnPesquisar.pack()

tkePesquisa = tk.Entry(tela)
tkePesquisa.pack()

listbox = tk.Listbox(tela, width=60, height=10)
listbox.pack()
tela.mainloop()