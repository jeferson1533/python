import tkinter as tk

janela= tk.Tk()
janela.title("Minha Janela")
janela.geometry("400x300")

label = tk.Label(janela, text="Olá, Mundo!")
label.pack(pady=10)

botao = tk.Button(janela, text="Clique aqui", command=janela.destroy)
botao.pack(pady=10)

janela.mainloop()