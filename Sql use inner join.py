import tkinter as tk
from tkinter import ttk
import pyodbc
import pandas as pd

conexion = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=localhost\\SQLEXPRESS;'
    'DATABASE=AdventureWorks2022;'
    'Trusted_Connection=yes;'
)

consultas = {
    1: "SELECT p.ProductID, p.Name AS ProductName, s.Name AS SubCategory \nFROM Production.Product p \nINNER JOIN Production.ProductSubcategory s \nON p.ProductSubcategoryID = s.ProductSubcategoryID;",
    2: "SELECT s.Name AS SubCategory, c.Name AS Category  \nFROM Production.ProductSubcategory s  \nINNER JOIN Production.ProductCategory c  \nON s.ProductCategoryID = c.ProductCategoryID; ",
    3:"SELECT p.ProductID, p.Name AS ProductName, c.Name AS Category\nFROM Production.Product p\nINNER JOIN Production.ProductSubcategory s ON p.ProductSubcategoryID = s.ProductSubcategoryID\nINNER JOIN Production.ProductCategory c ON s.ProductCategoryID = c.ProductCategoryID;",
    4:"SELECT p.ProductID, p.Name, ph.ThumbnailPhotoFileName, ph.LargePhotoFileName\nFROM Production.Product p\nINNER JOIN Production.ProductProductPhoto pp ON p.ProductID = pp.ProductID\nINNER JOIN Production.ProductPhoto ph ON pp.ProductPhotoID = ph.ProductPhotoID;",
    5:"SELECT p.ProductID, p.Name, r.ReviewerName, r.Rating, r.Comments\nFROM Production.Product p\nINNER JOIN Production.ProductReview r ON p.ProductID = r.ProductID;",
    6:"SELECT p.ProductID, p.Name, i.LocationID, i.Quantity\nFROM Production.Product p\nINNER JOIN Production.ProductInventory i ON p.ProductID = i.ProductID;",
    7:"SELECT i.ProductID, l.LocationID, l.Name AS LocationName, i.Quantity\nFROM Production.ProductInventory i\nINNER JOIN Production.Location l ON i.LocationID = l.LocationID;",
    8:"SELECT p.ProductID, p.Name, w.WorkOrderID, w.OrderQty, w.ScrappedQty\nFROM Production.Product p\nINNER JOIN Production.WorkOrder w ON p.ProductID = w.ProductID;",
    9:"SELECT w.WorkOrderID, w.ProductID, w.ScrappedQty, s.Name AS ScrapReason\nFROM Production.WorkOrder w\nINNER JOIN Production.ScrapReason s ON w.ScrapReasonID = s.ScrapReasonID;",
    10:"SELECT p.ProductID, p.Name, t.TransactionID, t.TransactionDate, t.Quantity, t.ActualCost\nFROM Production.Product p\nINNER JOIN Production.TransactionHistory t ON p.ProductID = t.ProductID;"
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