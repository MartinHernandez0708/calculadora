
import tkinter as tk
import math

fuente = ("Time", 32)
botones = []

def add_letter(boton):
    texto = str(boton.cget("text"))
    barra_texto.insert(tk.END, texto)

def limpiar_texto():
    barra_texto.delete(0, tk.END)

def solucion():
    solved = eval(barra_texto.get())
    barra_texto.delete(0, tk.END)
    barra_texto.insert(tk.END, solved)

ventana = tk.Tk()
ventana.wm_state("zoomed")
ventana.geometry("500x500+500+100")

marco = tk.Frame()
marco.pack(anchor="center", expand=True)

barra_texto = tk.Entry(marco, font=fuente)
barra_texto.grid(column=0, row=0, columnspan=4)

for boton in range(10):
    new_button = tk.Button(marco,text=boton, font=fuente)
    botones.append(new_button)

botones[0].grid(column=0, row=1, sticky="nsew", ipadx=5, ipady=5)
botones[0].config(command=lambda:add_letter(botones[0]))
botones[1].grid(column=1, row=1, sticky="nsew", ipadx=5, ipady=5)
botones[1].config(command=lambda:add_letter(botones[1]))
botones[2].grid(column=2, row=1, sticky="nsew", ipadx=5, ipady=5)
botones[2].config(command=lambda:add_letter(botones[2]))
botones[3].grid(column=3, row=1, sticky="nsew", ipadx=5, ipady=5)
botones[3].config(command=lambda:add_letter(botones[3]))
botones[4].grid(column=0, row=2, sticky="nsew", ipadx=5, ipady=5)
botones[4].config(command=lambda:add_letter(botones[4]))
botones[5].grid(column=1, row=2, sticky="nsew", ipadx=5, ipady=5)
botones[5].config(command=lambda:add_letter(botones[5]))
botones[6].grid(column=2, row=2, sticky="nsew", ipadx=5, ipady=5)
botones[6].config(command=lambda:add_letter(botones[6]))
botones[7].grid(column=3, row=2, sticky="nsew", ipadx=5, ipady=5)
botones[7].config(command=lambda:add_letter(botones[7]))
botones[8].grid(column=0, row=3, sticky="nsew", ipadx=5, ipady=5)
botones[8].config(command=lambda:add_letter(botones[8]))
botones[9].grid(column=1, row=3, sticky="nsew", ipadx=5, ipady=5)
botones[9].config(command=lambda:add_letter(botones[9]))

boton_plus = tk.Button(marco, text="+", font=fuente)
boton_plus.config(command=lambda: add_letter(boton_plus))
boton_plus.grid(column=2, row=3, sticky="nsew", ipadx=5, ipady=5)

boton_minus = tk.Button(marco, text="-", font=fuente)
boton_minus.config(command=lambda: add_letter(boton_minus))
boton_minus.grid(column=3, row=3, sticky="nsew", ipadx=5, ipady=5)

boton_multi = tk.Button(marco, text="*", font=fuente)
boton_multi.config(command=lambda: add_letter(boton_multi))
boton_multi.grid(column=0, row=4, sticky="nsew", ipadx=5, ipady=5)

boton_split = tk.Button(marco, text="/", font=fuente)
boton_split.config(command=lambda: add_letter(boton_split))
boton_split.grid(column=1, row=4, sticky="nsew", ipadx=5, ipady=5)

boton_punto = tk.Button(marco, text=".", font=fuente)
boton_punto.config(command=lambda: add_letter(boton_punto))
boton_punto.grid(column=2, row=4, sticky="nsew", ipadx=5, ipady=5)

boton_borrar = tk.Button(marco, text="<", font=fuente)
boton_borrar.grid(column=3, row=4, sticky="nsew", ipadx=5, ipady=5)
boton_borrar.config(command=limpiar_texto)

boton_resolver = tk.Button(marco, text="-->", font=fuente)
boton_resolver.grid(column=2, row=5, columnspan=2, sticky="nsew", ipadx=5, ipady=5)
boton_resolver.config(command=solucion)

boton_parentesis_1 = tk.Button(marco, text="(", font=fuente)
boton_parentesis_1.grid(column=0, row=5, sticky="nsew", ipadx=5, ipady=5)
boton_parentesis_1.config(command=lambda: add_letter(boton_parentesis_1))

boton_parentesis_2 = tk.Button(marco, text=")", font=fuente)
boton_parentesis_2.grid(column=1, row=5, sticky="nsew", ipadx=5, ipady=5)
boton_parentesis_2.config(command=lambda: add_letter(boton_parentesis_2))

marco_historial = tk.Frame(background="Red")
marco_historial.pack(anchor="e")

ventana.mainloop()