from transformer import transformar_condicion


def evaluar_condicion(row, condicion):
    try:
        entorno = row.to_dict()
        return eval(condicion, {}, entorno)
    except:
        return False


def ejecutar_validaciones(df, vectores):

    resultados = []

    for _, row in df.iterrows():

        id_encuesta = row.get("ID_CAT_ENCUESTAS_INFO")

        for _, v in vectores.iterrows():

            # ✅ normalizar tipo
            tipo = str(v.get("TIPO", "")).strip().upper()

            # ✅ excluir H
            if tipo not in ["I", "O"]:
                continue

            nombre_vector = v.get("NOMBRE VECTOR 2026")

            precond_raw = v.get("FILTRO / PRECONDICIÓN\nENAPROCE 2026")
            algoritmo_raw = v.get("ALGORITMO \n (valor teórico)\nENAPROCE 2026")

            # -----------------------------
            # 🔧 limpiar textos
            # -----------------------------
            precond = transformar_condicion(precond_raw)
            algoritmo = transformar_condicion(algoritmo_raw)

            # -----------------------------
            # 🔵 PASO 1: evaluar precondición
            # -----------------------------
            if precond:

                if not evaluar_condicion(row, precond):
                    continue

            # -----------------------------
            # 🔴 PASO 2: evaluar error
            # -----------------------------
            if algoritmo:

                if evaluar_condicion(row, algoritmo):

                    resultados.append({
                        "ID": id_encuesta,
                        "VECTOR": nombre_vector,
                        "TIPO": tipo,
                        "PRECONDICION": precond,
                        "ERROR": algoritmo
                    })

    return resultados