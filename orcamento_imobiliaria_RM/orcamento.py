import csv

class Imovel:
    def __init__(self, tipo, quartos=1, garagem=False, vagas_estudio=0, tem_criancas=True):
        self.tipo = tipo
        self.quartos = quartos
        self.garagem = garagem
        self.vagas_estudio = vagas_estudio
        self.tem_criancas = tem_criancas

    def calcular_aluguel(self):
        if self.tipo == "apartamento":
            valor = 700
            if self.quartos == 2:
                valor += 200
            if self.garagem:
                valor += 300
            if not self.tem_criancas:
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
        else:
            valor = 0

        return valor


class Orcamento:
    def __init__(self, imovel, parcelas_contrato):
        self.imovel = imovel
        self.valor_contrato = 2000
        self.parcelas_contrato = parcelas_contrato if parcelas_contrato <= 5 else 5

    def exibir_orcamento(self):
        aluguel = self.imovel.calcular_aluguel()
        valor_parcela = self.valor_contrato / self.parcelas_contrato

        print("\n===== ORÇAMENTO =====")
        print(f"Aluguel mensal: R$ {aluguel:.2f}")
        print(f"Contrato total: R$ {self.valor_contrato:.2f}")
        print(f"Parcelado em {self.parcelas_contrato}x de R$ {valor_parcela:.2f}")

    def gerar_csv(self):
        aluguel = self.imovel.calcular_aluguel()
        valor_parcela = self.valor_contrato / self.parcelas_contrato

        with open("parcelas.csv", "w", newline="") as arquivo:
            writer = csv.writer(arquivo)
            writer.writerow(["Mes", "Aluguel", "Parcela Contrato", "Total"])

            for mes in range(1, 13):
                if mes <= self.parcelas_contrato:
                    total = aluguel + valor_parcela
                    parcela = valor_parcela
                else:
                    total = aluguel
                    parcela = 0

                writer.writerow([mes, aluguel, parcela, total])

        print("Arquivo parcelas.csv gerado com sucesso!")


# ================= PROGRAMA PRINCIPAL =================

print("=== GERADOR DE ORÇAMENTO R.M ===")

tipo = input("Tipo de imóvel (apartamento/casa/estudio): ").lower()

if tipo in ["apartamento", "casa"]:
    quartos = int(input("Quantidade de quartos (1 ou 2): "))
    garagem = input("Deseja garagem? (s/n): ").lower() == "s"

    if tipo == "apartamento":
        criancas = input("Possui crianças? (s/n): ").lower() == "s"
        imovel = Imovel(tipo, quartos, garagem, 0, criancas)
    else:
        imovel = Imovel(tipo, quartos, garagem)

elif tipo == "estudio":
    vagas = int(input("Quantidade de vagas: "))
    imovel = Imovel(tipo, vagas_estudio=vagas)

else:
    print("Tipo inválido!")
    exit()

parcelas = int(input("Parcelar contrato em até 5x: "))

orcamento = Orcamento(imovel, parcelas)
orcamento.exibir_orcamento()

gerar = input("Deseja gerar arquivo CSV? (s/n): ").lower()
if gerar == "s":
    orcamento.gerar_csv()
