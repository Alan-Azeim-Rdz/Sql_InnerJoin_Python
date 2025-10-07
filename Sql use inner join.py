import tkinter as tk
from tkinter import ttk
import pyodbc
import pandas as pd

conexion = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER= 192.168.1.14\\SQLEXPRESS,1433;'
    'DATABASE=AdventureWorks2022;'
    'UID=TEST;'
    'PWD=12345678;'
)

consultas = {
    1:"SELECT * FROM Vista_Producto_SubCategoria",
    2:"SELECT * FROM Vista_SubCategoria_Categoria",
    3:"SELECT * FROM Vista_Producto_Subcategoria_Producto",
    4:"SELECT * FROM Vista_Producto_Fotos",
    5:"SELECT * FROM Vista_Producto_Reseña",
    6:"SELECT * FROM Vista_Producto_Inventario",
    7:"SELECT * FROM Vista_Inventario_Ubicacion",
    8:"SELECT * FROM Vista_Producto_OrdenesTrabajo",
    9:"SELECT * FROM Vista_OrdenesTrabajo_RazonDespido",
    10:"SELECT * FROM Vista_Producto_Historial"
}

# Ejecutar y mostrar
def ejecutar_consulta(n):
    df = pd.read_sql(consultas[n], conexion)
    print(df)  # puedes mostrar en consola
    # O también llenar un Treeview de Tkinter aquí

root = tk.Tk()
root.title("Consultas INNER JOIN")


for i in range(1, len(consultas)+1):
    boton = tk.Button(root, text=f"Consulta {i}", command=lambda i=i: ejecutar_consulta(i))
    boton.pack(pady=5)

root.mainloop()
conexion.close()