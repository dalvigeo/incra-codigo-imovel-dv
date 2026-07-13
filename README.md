# Dígito verificador do código de imóvel rural do INCRA/SNCR

Este repositório documenta um algoritmo para cálculo e validação do dígito verificador do código de imóvel rural utilizado no âmbito do INCRA/SNCR.

O método foi identificado por engenharia reversa a partir da análise de diversos códigos válidos e posteriormente testado com novas amostras independentes, apresentando correspondência integral nos exemplos avaliados.

O repositório inclui:

* descrição textual do algoritmo;
* implementação em Python;
* expressão para uso no QGIS;
* exemplos de códigos válidos utilizados nos testes.

## Estrutura do código

O código completo possui 13 dígitos:

```text
XXXXXXXXXXXXD
```

Onde:

* os 12 primeiros dígitos formam o código-base;
* o último dígito é o dígito verificador.

Exemplo:

```text
5080200075104
```

Neste caso:

```text
Código-base:       508020007510
Dígito verificador: 4
```

## Algoritmo

Aos 12 dígitos do código-base são aplicados, respectivamente, os seguintes pesos:

```text
4, 5, 6, 7, 8, 9, 4, 5, 6, 7, 8, 9
```

Cada dígito é multiplicado pelo peso correspondente.

Em seguida, somam-se todos os produtos e calcula-se o resto da divisão por 11:

```text
resto = soma % 11
```

O dígito verificador é definido da seguinte forma:

```text
Se resto = 10:
    DV = 0
Caso contrário:
    DV = resto
```

## Exemplo de cálculo

Para o código-base:

```text
508020006432
```

Aplicam-se os pesos:

| Dígito | Peso | Produto |
| -----: | ---: | ------: |
|      5 |    4 |      20 |
|      0 |    5 |       0 |
|      8 |    6 |      48 |
|      0 |    7 |       0 |
|      2 |    8 |      16 |
|      0 |    9 |       0 |
|      0 |    4 |       0 |
|      0 |    5 |       0 |
|      6 |    6 |      36 |
|      4 |    7 |      28 |
|      3 |    8 |      24 |
|      2 |    9 |      18 |

A soma dos produtos é:

```text
190
```

O resto da divisão por 11 é:

```text
190 % 11 = 3
```

Portanto, o código completo é:

```text
5080200064323
```

## Implementação em Python

```python
def calcular_dv(codigo_base):
    codigo = str(codigo_base).zfill(12)

    if len(codigo) != 12 or not codigo.isdigit():
        raise ValueError(
            "O código-base deve possuir exatamente 12 dígitos."
        )

    pesos = [4, 5, 6, 7, 8, 9, 4, 5, 6, 7, 8, 9]

    soma = sum(
        int(digito) * peso
        for digito, peso in zip(codigo, pesos)
    )

    resto = soma % 11

    return 0 if resto == 10 else resto
```

Para gerar o código completo:

```python
def gerar_codigo_completo(codigo_base):
    codigo = str(codigo_base).zfill(12)
    dv = calcular_dv(codigo)

    return codigo + str(dv)
```

Exemplo:

```python
print(gerar_codigo_completo("508020007510"))
```

Resultado:

```text
5080200075104
```

## Validação de um código completo

```python
def validar_codigo(codigo_completo):
    codigo = str(codigo_completo).zfill(13)

    if len(codigo) != 13 or not codigo.isdigit():
        return False

    codigo_base = codigo[:12]
    dv_informado = int(codigo[12])
    dv_calculado = calcular_dv(codigo_base)

    return dv_informado == dv_calculado
```

Exemplo:

```python
print(validar_codigo("5080200075104"))
```

Resultado:

```text
True
```

## Expressão para QGIS

A expressão abaixo verifica se um código completo é válido.

Ela também normaliza valores armazenados como números, adicionando zeros à esquerda até completar 13 dígitos.

Substitua `"CCIR"` pelo nome do campo utilizado na camada.

```qgis
with_variable(
    'codigo',
    lpad(to_string("CCIR"), 13, '0'),

    with_variable(
        'base',
        left(@codigo, 12),

        with_variable(
            'dv_informado',
            to_int(right(@codigo, 1)),

            with_variable(
                'soma',
                  to_int(substr(@base, 1, 1))  * 4
                + to_int(substr(@base, 2, 1))  * 5
                + to_int(substr(@base, 3, 1))  * 6
                + to_int(substr(@base, 4, 1))  * 7
                + to_int(substr(@base, 5, 1))  * 8
                + to_int(substr(@base, 6, 1))  * 9
                + to_int(substr(@base, 7, 1))  * 4
                + to_int(substr(@base, 8, 1))  * 5
                + to_int(substr(@base, 9, 1))  * 6
                + to_int(substr(@base, 10, 1)) * 7
                + to_int(substr(@base, 11, 1)) * 8
                + to_int(substr(@base, 12, 1)) * 9,

                with_variable(
                    'resto',
                    @soma % 11,

                    @dv_informado =
                    if(@resto = 10, 0, @resto)
                )
            )
        )
    )
)
```

A expressão retorna:

```text
TRUE
```

quando o código é válido, e:

```text
FALSE
```

quando o código é inválido.

## Exemplos validados

Alguns dos códigos utilizados para validar o algoritmo:

```text
5030610142812
5030610142901
5030610143037
5030610143118
5030610143207
5030610143380

5080200064323
5080200064404
5080200064676
5080200064757
5080200065567
5080200065648

5080200075104
5080200075287
5080200075520
5080200075953
5080200076178
5080200076763
5080200076844

0000192443091
0000192443172
0000192443253
0000192443334
0000192443415
0000192443687
```

## Observações importantes

Este algoritmo foi identificado por engenharia reversa, a partir da análise de códigos válidos de imóveis rurais, e validado posteriormente com novas amostras independentes.

Até o momento da publicação deste repositório, não foi localizada documentação técnica oficial do INCRA descrevendo publicamente esse método de cálculo.

Por esse motivo, embora o algoritmo tenha apresentado correspondência integral em todas as amostras utilizadas nos testes, não se pode afirmar, sem documentação oficial adicional, que ele represente necessariamente todas as regras internas ou exceções eventualmente existentes nos sistemas do INCRA ou do SNCR.

Este projeto não possui vínculo oficial com o INCRA.

## Licença

Este projeto é disponibilizado sob a licença MIT.

Consulte o arquivo `LICENSE` para mais informações.

## Autor

Desenvolvido por Otavio Gabrieli Dalvi.

GitHub: `@otaviodalvi`
