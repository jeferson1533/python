import tkinter as tk
janela = tk.Tk()
janela.geometry("400x300")
janela.title("saudação amistosa")
label= tk.Label(janela, text= "digite o seu nome")
label.pack(pady=12)

entrada= tk.Entry(janela,text="", bg="white", fg="black")
entrada.pack(pady=12)

botao= tk.Button(janela, text="saudar", command=lambda: saudar())
botao.pack(pady=12)

def saudar():
    nome = entrada.get()
    saudacao = f"Olá, {nome}! Bem-vindo(a)!"
    label.config(text=saudacao)
    entrada.delete(0, tk.END)

janela.mainloop()