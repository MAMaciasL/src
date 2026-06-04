def transformar_condicion(cond):
    if cond is None:
        return ""

    cond = str(cond)

    cond = cond.replace("<>", "!=")
    cond = cond.replace("=", "==")

    cond = cond.replace("\n", " and ")
    cond = cond.replace("AND", "and")
    cond = cond.replace("OR", "or")

    cond = cond.replace("NULL", "None")

    return cond


def limpiar_variables(texto):
    if texto is None:
        return []

    texto = str(texto)

    variables = texto.split("\n")
    variables = [v.strip() for v in variables if v.strip()]

    return variables