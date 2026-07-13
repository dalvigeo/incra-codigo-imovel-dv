def calcular_dv_ccir(codigo_base):
    codigo = str(codigo_base).zfill(12)

    if len(codigo) != 12 or not codigo.isdigit():
        raise ValueError("O código-base deve possuir exatamente 12 dígitos.")

    pesos = [4, 5, 6, 7, 8, 9, 4, 5, 6, 7, 8, 9]

    soma = sum(
        int(digito) * peso
        for digito, peso in zip(codigo, pesos)
    )

    resto = soma % 11

    return 0 if resto == 10 else resto