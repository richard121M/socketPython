import socket
import threading
import json
import tkinter as tk

from src.online import *

def ao_fechar(janela):
    print("Janela fechada pelo usuário!")
    parar.set()     
    server.close()
    janela.destroy()  # Encerra a janela de fato

def verificar_fila(janela, listbox):
    try:
        listbox.delete(0, tk.END)
        for pos in list(clientes.keys()):
            listbox.insert(tk.END, clientes[pos])
    except len(list(clientes.keys())) ==0:
        pass
    janela.after(100, verificar_fila, janela, listbox)


def tela():
    janela = tk.Tk()
    janela.title("Sevidor")
    janela.geometry("200x400")

    scrollbar = tk.Scrollbar(janela)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    listbox = tk.Listbox(janela, selectmode=tk.SINGLE, yscrollcommand=scrollbar.set, width=30, height=8)

    texto = tk.Label(
        janela,
        text=f"porta: {SERVER}",
        font=("Arial", 12),
        fg="#1f2937",
    )
    texto02 = tk.Label(
        janela,
        text="Olá, mundo!",
        font=("Arial", 12),
        fg="#1f2937",
    )

    janela.protocol("WM_DELETE_WINDOW",  lambda: ao_fechar(janela))

    texto.pack()
    texto02.pack()

    listbox.pack()
    scrollbar.config(command=listbox.yview)

    janela.after(100, verificar_fila, janela, listbox)
    janela.mainloop()


print("iniciando o Sevidor. . .")
threading.Thread(target=start, daemon=True).start()
tela()