import tkinter as tk  # Traemos las herramientas de interfaz

#-------------------------------------------------------------------------------------------------
# 1. Variables

# Crear la base
ventana = tk.Tk()
ventana.title("Calculadora")
ventana.configure(bg="#f3f3f3")  # Color de fondo gris claro

# Crear la pantalla (donde salen los números)
pantalla = tk.Entry(ventana, font=("Arial", 22), borderwidth=2, relief="flat", justify="right")
pantalla.grid(row=0, column=0, columnspan=4, padx=10, pady=20)

# Variables para "recordar" datos
primer_numero = 0
operacion = ""

#-------------------------------------------------------------------------------------------------
# 2. Funciones 

# Función para que los botones escriban en la pantalla 
def click_boton(valor):
    actual = pantalla.get() # Obtiene lo que ya hay en la pantalla
    pantalla.delete(0, tk.END) # Borra la pantalla para actualizarla
    pantalla.insert(0, str(actual) + str(valor)) # Pone lo anterior + el nuevo número

# Función para el botón de borrar
def borrar():
    pantalla.delete(0, tk.END)

# Función para el botón de suma
def boton_suma():
    global primer_numero
    global operacion
    operacion = "+"
    primer_numero = pantalla.get() # Guardamos lo que hay en pantalla
    pantalla.delete(0, tk.END)     # Limpiamos para el siguiente número

# Función para el botón de resta
def boton_resta():
    global primer_numero
    global operacion
    operacion = "-"
    primer_numero = pantalla.get() # Guardamos lo que hay en pantalla
    pantalla.delete(0, tk.END)     # Limpiamos para el siguiente número

# Función para el botón de multiplicación
def boton_multiplicacion():
    global primer_numero
    global operacion
    operacion = "*"
    primer_numero = pantalla.get() # Guardamos lo que hay en pantalla
    pantalla.delete(0, tk.END)     # Limpiamos para el siguiente número

# Función para el botón de división
def boton_division():
    global primer_numero
    global operacion
    operacion = "/"
    primer_numero = pantalla.get() # Guardamos lo que hay en pantalla
    pantalla.delete(0, tk.END)     # Limpiamos para el siguiente número

# Función para el botón de borrar unidad
def boton_borrar_unidad():
    actual = pantalla.get() # Obtiene lo que ya hay en la pantalla
    pantalla.delete(0, tk.END) # Borra la pantalla para actualizarla
    pantalla.insert(0, actual[:-1]) # Pone lo anterior sin el último carácter

# Función para el botón de modulo
def boton_modulo():
    global primer_numero
    global operacion
    operacion = "%"
    primer_numero = pantalla.get() # Guardamos lo que hay en pantalla
    pantalla.delete(0, tk.END)     # Limpiamos para el siguiente número

# Función para calcular el resultado
def resultado():
    global primer_numero
    segundo_numero = pantalla.get() # Tomamos el número que el usuario escribió después del operador
    pantalla.delete(0, tk.END)      # Borramos la pantalla para mostrar el resultado
    
    if operacion == "+":
        # Convertimos a entero (int) para poder sumar
        suma = int(primer_numero) + int(segundo_numero)
        pantalla.insert(0, suma)    

    if operacion == "-":
        # Convertimos a entero (int) para poder restar
        resta = int(primer_numero) - int(segundo_numero)
        pantalla.insert(0, resta)

    if operacion == "*":
        # Convertimos a entero (int) para poder multiplicar
        multiplicacion = int(primer_numero) * int(segundo_numero)
        pantalla.insert(0, multiplicacion)

    if operacion == "/":
        # Convertimos a entero (int) para poder dividir
        division = int(primer_numero) / int(segundo_numero)
        pantalla.insert(0, division)

    if operacion == "%":
        # Convertimos a entero (int) para poder calcular el módulo
        modulo = int(primer_numero) % int(segundo_numero)
        pantalla.insert(0, modulo)

#-------------------------------------------------------------------------------------------------
# 3. Crear los botones numéricos

# Botón 1
boton1 = tk.Button(ventana, text="1", width=5, height=2, command=lambda: click_boton(1))
boton1.grid(row=3, column=0, padx=5, pady=5)

# Botón 2
boton2 = tk.Button(ventana, text="2", width=5, height=2, command=lambda: click_boton(2))
boton2.grid(row=3, column=1, padx=5, pady=5)

# Botón 3
boton3 = tk.Button(ventana, text="3", width=5, height=2, command=lambda: click_boton(3))
boton3.grid(row=3, column=2, padx=5, pady=5)

# Botón 4
boton4 = tk.Button(ventana, text="4", width=5, height=2, command=lambda: click_boton(4))
boton4.grid(row=2, column=0, padx=5, pady=5)

# Botón 5
boton5 = tk.Button(ventana, text="5", width=5, height=2, command=lambda: click_boton(5))
boton5.grid(row=2, column=1, padx=5, pady=5)

# Botón 6
boton6 = tk.Button(ventana, text="6", width=5, height=2, command=lambda: click_boton(6))
boton6.grid(row=2, column=2, padx=5, pady=5)

# Botón 7
boton7 = tk.Button(ventana, text="7", width=5, height=2, command=lambda: click_boton(7))
boton7.grid(row=1, column=0, padx=5, pady=5)

# Botón 8
boton8 = tk.Button(ventana, text="8", width=5, height=2, command=lambda: click_boton(8))
boton8.grid(row=1, column=1, padx=5, pady=5)

# Botón 9
boton9 = tk.Button(ventana, text="9", width=5, height=2, command=lambda: click_boton(9))
boton9.grid(row=1, column=2, padx=5, pady=5)

# Botón 0
boton0 = tk.Button(ventana, text="0", width=5, height=2, command=lambda: click_boton(0))
boton0.grid(row=4, column=0, padx=5, pady=5)

# Botón DEL (va en la fila 1, columna 3)
boton_borrar = tk.Button(ventana, text="DEL", width=5, height=2, command=boton_borrar_unidad)
boton_borrar.grid(row=1, column=3, padx=5, pady=5)

# Botón AC (va en la fila 1, columna 4)
boton_borrar = tk.Button(ventana, text="AC", width=5, height=2, command=borrar)
boton_borrar.grid(row=1, column=4, padx=5, pady=5)

# Botón de suma (colócalo en la fila 3, columna 3)
boton_mas = tk.Button(ventana, text="+", width=5, height=2, command=boton_suma)
boton_mas.grid(row=3, column=3, padx=5, pady=5)

# Botón de resta (colócalo en la fila 3, columna 4)
boton_menos = tk.Button(ventana, text="-", width=5, height=2, command=boton_resta)
boton_menos.grid(row=3, column=4, padx=5, pady=5)

# Botón de multiplicación (colócalo en la fila 2, columna 3)
boton_por = tk.Button(ventana, text="*", width=5, height=2, command=boton_multiplicacion)
boton_por.grid(row=2, column=3, padx=5, pady=5)

# Botón de división (colócalo en la fila 2, columna 4)
boton_entre = tk.Button(ventana, text="/", width=5, height=2, command=boton_division)
boton_entre.grid(row=2, column=4, padx=5, pady=5)

# Botón de % (colócalo en la fila 4, columna 3)
boton_modulo = tk.Button(ventana, text="%", width=5, height=2, command=boton_modulo)
boton_modulo.grid(row=4, column=3, padx=5, pady=5)

# Botón igual (colócalo en la fila 4, columna 4)
boton_igual = tk.Button(ventana, text="=", width=5, height=2, command=resultado)
boton_igual.grid(row=4, column=4, padx=5, pady=5)

#-------------------------------------------------------------------------------------------------
# 4. Mantener la ventana abierta
ventana.mainloop()