import pandas as pd

def cargar_datos(ruta):
    df = pd.read_excel(ruta, engine="openpyxl")
    df.columns = df.columns.str.strip()
    return df

def cargar_vectores(ruta):
    vectores = pd.read_excel(ruta, engine="openpyxl")
    vectores.columns = vectores.columns.str.strip()
    return vectores