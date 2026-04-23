import csv


# =========================
# CLASSE IMÓVEL
# =========================
class Imovel:
    def __init__(self, tipo, quartos=1, garagem=False, criancas=True, vagas_estudio=0):
        self.tipo = tipo
        self.quartos = quartos
        self.garagem = garagem
        self.criancas = criancas
        self.vagas_estudio = vagas_estudio

    def calcular_aluguel(self):
        valor = 0

        if self.tipo == "apartamento":
            valor = 700
            if self.quartos == 2:
                valor += 200
            if self.garagem:
                valor += 300
            if not self.criancas:
                valor *= 0.95

        elif self.tipo == "casa":
            valor = 900
            if self.quartos == 2:
                valor += 250
            if self.garagem:
                valor += 300

        elif self.tipo == "estudio":
            valor = 1200
            if self.vagas_estudio >= 2:
                valor += 250
                if self.vagas_estudio > 2:
                    valor += (self.vagas_estudio - 2) * 60

        return round(valor, 2)


# =========================
# CLASSE CONTRATO
# =========================
class Contrato:
    def __init__(self, parcelas):
        self.valor_total = 2000
        self.parcelas = parcelas

    def valor_parcela(self):
        return round(self.valor_total / self.parcelas, 2)


# =========================
# CLASSE ORÇAMENTO
# =========================
class Orcamento:
    def __init__(self, imovel, contrato, local):
        self.imovel = imovel
        self.contrato = contrato
        self.local = local

    def exibir(self):
        aluguel = self.imovel.calcular_aluguel()
        parcela = self.contrato.valor_parcela()

        print("\n=== ORÇAMENTO ===")
        print(f"Local: {self.local}")
        print(f"Tipo: {self.imovel.tipo}")
        print(f"Aluguel mensal: R$ {aluguel:.2f}")
        print(f"Contrato: R$ {self.contrato.valor_total:.2f}")

        print("\nParcelas:")
        for i in range(1, self.contrato.parcelas + 1):
            print(f"Parcela {i}: R$ {parcela:.2f}")

        print("\nResumo 12 meses:")
        for mes in range(1, 13):
            contrato_mes = parcela if mes <= self.contrato.parcelas else 0
            print(f"Mês {mes}: Aluguel R$ {aluguel:.2f} | Contrato R$ {contrato_mes:.2f}")

    def gerar_csv(self):
        aluguel = self.imovel.calcular_aluguel()
        parcela = self.contrato.valor_parcela()

        with open("orcamento_imobiliaria.csv", "w", newline="", encoding="utf-8") as arquivo:
            writer = csv.writer(arquivo)

            writer.writerow(["Local", self.local])
            writer.writerow(["Tipo", self.imovel.tipo])
            writer.writerow([])
            writer.writerow(["Mês", "Aluguel", "Contrato"])

            for mes in range(1, 13):
                contrato_mes = parcela if mes <= self.contrato.parcelas else 0
                writer.writerow([mes, aluguel, contrato_mes])


# =========================
# INTERFACE
# =========================
def main():
    print("=== SISTEMA IMOBILIÁRIO ===")

    local = input("Local: ")

    print("\n1 - Apartamento\n2 - Casa\n3 - Estúdio")
    tipo_opcao = input("Escolha: ")

    if tipo_opcao == "1":
        tipo = "apartamento"
    elif tipo_opcao == "2":
        tipo = "casa"
    elif tipo_opcao == "3":
        tipo = "estudio"
    else:
        print("Inválido")
        return

    quartos = 1
    garagem = False
    criancas = True
    vagas = 0

    if tipo in ["apartamento", "casa"]:
        quartos = int(input("Quartos (1 ou 2): "))
        garagem = input("Garagem (s/n): ").lower() == "s"

        if tipo == "apartamento":
            criancas = input("Tem crianças? (s/n): ").lower() == "s"

    else:
        vagas = int(input("Vagas: "))

    parcelas = int(input("Parcelas (1 a 5): "))

    imovel = Imovel(tipo, quartos, garagem, criancas, vagas)
    contrato = Contrato(parcelas)
    orcamento = Orcamento(imovel, contrato, local)

    orcamento.exibir()
    orcamento.gerar_csv()


if __name__ == "__main__":
    main()