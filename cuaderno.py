import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageDraw, ImageFont
import textwrap

ventana = tk.Tk()
ventana.title("El Fabuloso Cuaderno Cuadriculado")
ventana.geometry("500x550")
ventana.configure(bg="#FDFD96")

# Para el logo
try:
    logo = tk.PhotoImage(file='imagenes/PixelLogoSprite.png')
    ventana.iconphoto(False, logo)
except:
    pass

def procesar_escritura():
    try:
        # Para obtener datos de la interfaz
        texto = entrada_texto.get()
        posX = int(entrada_x.get())
        posY = int(entrada_y.get())
        nombre_archivo = entrada_nombre.get()

        if not nombre_archivo:
            messagebox.showwarning("Atención", "Agrega un nombre al archivo")
            return

        # Para abrir la hoja y convertimos a RGBA para aplicar transparencia
        background_image = Image.open("imagenes/hoja_cuadriculada.jpg").convert("RGBA")
        
        # Para crear la capa blanca (150 es la opacidad - puedes bajarlo a 100 si quieres que se vea más la cuadrícula)
        capa_blanca = Image.new("RGBA", background_image.size, (255, 255, 255, 150))

        # Para combinar la hoja con la capa blanca
        background_image = Image.alpha_composite(background_image, capa_blanca)

        # Convertir a RGB para poder guardar como JPEG
        background_image = background_image.convert("RGB")

        # Cargar fuente
        fnt = ImageFont.truetype("Arial.ttf", 14)
        d = ImageDraw.Draw(background_image)

        # textwrap divide el texto automáticamente (si la letra es más grande, se baja el width)
        lineas = textwrap.wrap(texto, width=55)

        # Para dibujar línea por línea
        for linea in lineas:
            d.text((posX, posY), linea, font=fnt, fill=(0, 0, 0))
            alto_linea = 28 
            posY += alto_linea

        # Guardar y mostrar
        nombre_final = nombre_archivo + ".jpg"
        background_image.save(nombre_final)
        background_image.show()

        messagebox.showinfo(f"Tu archivo {nombre_final} ha sido guardado.")

        #Para limpiar el cuadro de texto para la siguiente página
        entrada_texto.delete(0, tk.END)
        entrada_nombre.delete(0, tk.END)

    #Mensajes para errores
    except ValueError:
        messagebox.showerror("Error", "X e Y deben ser números enteros")
    except FileNotFoundError:
        messagebox.showerror("Error", "No se encontró 'hoja_cuadriculada.jpg' o 'Arial.ttf'")
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error inesperado: {e}")

#Elementos visuales
# width es la cantidad de letras que caben a lo ancho
# font con un número alto hace que el cuadro sea más alto
# ipady añade X píxeles de espacio arriba y abajo por dentro del cuadro
tk.Label(ventana, text="Escribir:", font=("Arial", 20, "bold"), bg="#FDFD96").pack(pady=(10, 5))
entrada_texto = tk.Entry(ventana, width=40, font=("Arial", 14), justify='center', borderwidth=2)
entrada_texto.pack(pady=(0, 15), ipady=12)

tk.Label(ventana, text="Posición X:", font=("Arial", 20, "bold"), bg="#FDFD96").pack()
entrada_x = tk.Entry(ventana, width=15, font=("Arial", 14), justify='center', borderwidth=2)
entrada_x.insert(0, "22")
entrada_x.pack(pady=(0, 15), ipady=8)

tk.Label(ventana, text="Posición Y:", font=("Arial", 20, "bold"), bg="#FDFD96").pack()
entrada_y = tk.Entry(ventana, width=15, font=("Arial", 14), justify='center', borderwidth=2)
entrada_y.insert(0, "20")
entrada_y.pack(pady=(0, 15), ipady=8)

tk.Label(ventana, text="Nombre del archivo (sin .jpg):", font=("Arial", 20, "bold"), bg="#FDFD96").pack()
entrada_nombre = tk.Entry(ventana, width=30, font=("Arial", 14), justify='center', borderwidth=2)
entrada_nombre.pack(pady=(0, 15), ipady=10)

# Botón principal
btn_generar = tk.Button(ventana, 
                        text="Generar y guardar imagen", 
                        command=procesar_escritura,
                        bg="#F7E560", # Color normal 
                        activebackground="#FCF0CC", # Color cuando se hace clic
                        activeforeground="#000000", 
                        borderwidth=1,
                        relief="flat", #Para que se vea plano
                        font=("Arial", 18, "bold"),
                        # Para dar tamaño al botón sin que el texto toque los bordes
                        padx=20, 
                        pady=10,
                        cursor="hand2") # Para cambia el cursor a una mano

btn_generar.pack(pady=30) # Espacio por fuera del botón

ventana.mainloop()

#Gracias por probar el programa. Atte. Lourdes :) 