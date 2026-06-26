from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import os

ARQUIVO = "alunos.txt"

def salvar_dados():
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        for item in tabela.get_children():
            dados = tabela.item(item)["values"]

            linha = ";".join(map(str, dados))
            arquivo.write(linha + "\n")

def carregar_dados():
    if os.path.exists(ARQUIVO):

        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:

            for linha in arquivo:
                dados = linha.strip().split(";")
                tabela.insert("", END, values=dados)

# =========================
# FUNÇÃO CADASTRAR
# =========================
def cadastrar():
    nome = entry_nome.get()
    turma = combo_turma.get()
    nota1 = entry_nota1.get()
    nota2 = entry_nota2.get()
    nota3 = entry_nota3.get()


    if nome == "" or turma == "" or nota1 == "" or nota2 == "" or nota3 == "":
        messagebox.showwarning("Atenção", "Preencha todos os os campos!")


    else:
        media = (float(nota1) + float(nota2) + float(nota3)) / 3


        if media >= 7:
            situacao = "Aprovado"
        else:
            situacao = "Reprovado"


        tabela.insert('', END, values=(nome, turma, nota1, nota2, nota3, f"{media:.1f}", situacao))
        salvar_dados()

        messagebox.showinfo("Sucesso", "Aluno cadastrado com sucesso!")


        limpar()

# =========================
# FUNÇÃO LIMPAR
# =========================
def limpar():
    entry_nome.delete(0, END)
    combo_turma.set("")
    entry_nota1.delete(0, END)
    entry_nota2.delete(0, END)
    entry_nota3.delete(0, END)


# =========================
# JANELA PRINCIPAL
# =========================
janela = Tk()
janela.title("Sistema Escolar - Alunos do Vespasiano")
janela.geometry("950x600")
janela.configure(bg="#1f2937")


# =========================
# TÍTULO
# =========================
titulo = Label(
    janela,
    text="Cadastro de Notas dos Alunos do Vespasiano",
    font=("Arial", 22, "bold"),
    bg="#1f2937",
    fg="white"
)


titulo.pack(pady=20)


# =========================
# FRAME FORMULÁRIO
# =========================
frame_form = Frame(janela, bg="#374151")
frame_form.pack(padx=20, pady=10, fill="x")


# Nome
label_nome = Label(
    frame_form,
    text="Nome do Aluno",
    font=("Arial", 12),
    bg="#374151",
    fg="white"
)
label_nome.grid(row=0, column=0, padx=10, pady=10)


entry_nome = Entry(frame_form, font=("Arial", 12), width=25)
entry_nome.grid(row=1, column=0, padx=10, pady=5)


# Turma
label_turma = Label(
    frame_form,
    text="Turma",
    font=("Arial", 12),
    bg="#374151",
    fg="white"
)
label_turma.grid(row=0, column=1, padx=10, pady=10)


combo_turma = ttk.Combobox(frame_form, font=("Arial", 12), width=20)
combo_turma['values'] = (
    '1DS',
    '2DS',
    '3DS'
)
combo_turma.grid(row=1, column=1, padx=10, pady=5)


# Nota 1
label_nota1 = Label(
    frame_form,
    text="Nota 1ª Trimestre",
    font=("Arial", 12),
    bg="#374151",
    fg="white"
)
label_nota1.grid(row=0, column=2, padx=10, pady=10)


entry_nota1 = Entry(frame_form, font=("Arial", 12), width=15)
entry_nota1.grid(row=1, column=2, padx=10, pady=5)


# Nota 2
label_nota2 = Label(
    frame_form,
    text="Nota 2ª Trimestre",
    font=("Arial", 12),
    bg="#374151",
    fg="white"
)
label_nota2.grid(row=0, column=3, padx=10, pady=10)


entry_nota2 = Entry(frame_form, font=("Arial", 12), width=15)
entry_nota2.grid(row=1, column=3, padx=10, pady=5)

# Nota 3
label_nota3 = Label(
    frame_form,
    text="Nota 3ª Trimestre",
    font=("Arial", 12),
    bg="#374151",
    fg="white"
)
label_nota3.grid(row=0, column=4, padx=10, pady=10)


entry_nota3 = Entry(frame_form, font=("Arial", 12), width=15)
entry_nota3.grid(row=1, column=4, padx=10, pady=5)


# =========================
# BOTÕES
# =========================
frame_botoes = Frame(janela, bg="#1f2937")
frame_botoes.pack(pady=20)


botao_cadastrar = Button(
    frame_botoes,
    text="Cadastrar",
    font=("Arial", 12, "bold"),
    bg="#10b981",
    fg="white",
    width=15,
    cursor="hand2",
    command=cadastrar
)
botao_cadastrar.grid(row=0, column=0, padx=15)


botao_limpar = Button(
    frame_botoes,
    text="Limpar",
    font=("Arial", 12, "bold"),
    bg="#f59e0b",
    fg="white",
    width=15,
    cursor="hand2",
    command=limpar
)
botao_limpar.grid(row=0, column=1, padx=15)


botao_sair = Button(
    frame_botoes,
    text="Sair",
    font=("Arial", 12, "bold"),
    bg="#ef4444",
    fg="white",
    width=15,
    cursor="hand2",
    command=janela.destroy
)
botao_sair.grid(row=0, column=2, padx=15)


# =========================
# TABELA
# =========================
frame_tabela = Frame(janela)
frame_tabela.pack(padx=20, pady=20, fill="both", expand=True)


colunas = (
    'Nome',
    'Turma',
    'Nota 1ª Trimestre',
    'Nota 2ª Trimestre',
    'Nota 3ª Trimestre',
    'Média',
    'Situação'
)


tabela = ttk.Treeview(frame_tabela, columns=colunas, show='headings')


for coluna in colunas:
    tabela.heading(coluna, text=coluna)
    tabela.column(coluna, width=140)

tabela.pack(fill='both', expand=True)

carregar_dados()

# =========================
# LOOP PRINCIPAL
# =========================
janela.mainloop()