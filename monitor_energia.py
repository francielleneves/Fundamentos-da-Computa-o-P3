# Monitor de Consumo de Energia
# Fundamentos da Computação - UFMA (BICT) - Avaliação P3

TARIFA_PADRAO = 0.85  # tarifa usada se o usuário só apertar Enter (R$/kWh)


def ler_numero(mensagem, limite):
    # Lê um número maior que zero e menor ou igual ao limite
    while True:
        texto = input(mensagem).strip().replace(",", ".")  # aceita vírgula
        try:
            valor = float(texto)
        except ValueError:
            print("  Valor inválido. Digite um número (ex.: 0,85).")
            continue
        if valor <= 0:
            print("  O valor deve ser maior que zero.")
        elif valor > limite:
            print("  O valor não pode passar de", limite)
        else:
            return valor


def ler_tarifa():
    # Enter vazio = tarifa padrão; senão, valida o número digitado
    texto = input("Tarifa em R$/kWh (Enter = " + formatar(TARIFA_PADRAO) + "): ")
    if texto.strip() == "":
        return TARIFA_PADRAO
    while True:
        try:
            valor = float(texto.strip().replace(",", "."))
            if valor > 0:
                return valor
            print("  A tarifa deve ser maior que zero.")
        except ValueError:
            print("  Valor inválido. Digite um número (ex.: 0,85).")
        texto = input("Tarifa em R$/kWh: ")


def calcular(potencia, horas, dias, tarifa):
    # Aplica as fórmulas de consumo (kWh) e custo (R$)
    consumo = potencia * horas * dias / 1000
    custo = consumo * tarifa
    return consumo, custo


def pegar_consumo(aparelho):
    # Função auxiliar usada pelo sorted para ordenar
    return aparelho["consumo"]


def formatar(valor):
    # Mostra o número com 2 casas decimais e vírgula
    return f"{valor:.2f}".replace(".", ",")


# ---------- Programa principal ----------
print("=== MONITOR DE CONSUMO DE ENERGIA ===")
tarifa = ler_tarifa()
aparelhos = []  # lista de dicionários

# Cadastro: repete até o usuário digitar "fim"
while True:
    nome = input("\nNome do aparelho (ou 'fim' para encerrar): ").strip()
    if nome.lower() == "fim":
        break
    if nome == "":
        print("  O nome não pode ficar vazio.")
        continue
    potencia = ler_numero("Potência (W): ", 50000)
    horas = ler_numero("Horas de uso por dia: ", 24)
    dias = ler_numero("Dias de uso no mês: ", 31)
    consumo, custo = calcular(potencia, horas, dias, tarifa)
    aparelho = {"nome": nome, "potencia": potencia, "horas": horas,
                "dias": dias, "consumo": consumo, "custo": custo}
    aparelhos.append(aparelho)

if len(aparelhos) == 0:
    print("\nNenhum aparelho cadastrado. Encerrando.")
else:
    # Ordena do maior para o menor consumo
    ranking = sorted(aparelhos, key=pegar_consumo, reverse=True)

    # Relatório e acumulação dos totais
    consumo_total = 0
    custo_total = 0
    print("\n===== RELATÓRIO MENSAL =====")
    print("Tarifa usada: R$", formatar(tarifa), "por kWh\n")
    posicao = 1
    for aparelho in ranking:
        print(str(posicao) + "º", aparelho["nome"], "-",
              formatar(aparelho["consumo"]), "kWh - R$", formatar(aparelho["custo"]))
        consumo_total = consumo_total + aparelho["consumo"]
        custo_total = custo_total + aparelho["custo"]
        posicao = posicao + 1

    print("\nConsumo total:", formatar(consumo_total), "kWh")
    print("Custo total: R$", formatar(custo_total))

    # Extra: aparelho que mais pesa no custo (o 1º do ranking)
    maior = ranking[0]
    porcentagem = maior["custo"] / custo_total * 100
    print("Maior vilão:", maior["nome"], "-", formatar(porcentagem) + "% do custo total")
