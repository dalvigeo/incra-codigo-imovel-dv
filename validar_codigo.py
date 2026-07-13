def gerar_codigo_ccir(codigo_base):
    codigo = str(codigo_base).zfill(12)
    dv = calcular_dv_ccir(codigo)
    return codigo + str(dv)