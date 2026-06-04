from loader import cargar_datos, cargar_vectores
from rules_engine import ejecutar_validaciones
import pandas as pd


def main():

    print("Cargando datos...")
    df = cargar_datos("../data/Vaciado_ENAPROCE2026.xlsx")

    print("Cargando vectores...")
    vectores = cargar_vectores("../data/Vectores_Enaproce_2026_220526.xlsx")

    print("Ejecutando validaciones...")
    resultados = ejecutar_validaciones(df, vectores)

    df_resultados = pd.DataFrame(resultados)

    print("Guardando resultados...")

    df_resultados.to_excel(
        "../output/resultados_validacion.xlsx",
        index=False,
        engine="openpyxl"
    )

    print("✅ Proceso terminado")


if __name__ == "__main__":
    main()