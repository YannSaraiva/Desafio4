from datetime import datetime

class Funcionario:
    def __init__(self, nome, dataContratacao, salario):
        self.nome = nome
        self.dataContratacao = datetime.strptime(dataContratacao, "%d/%m/%Y")
        self.salario = salario

    def aumentarSalario(self, percentual):
        self.salario += self.salario * (percentual / 100)
        self.mensagem_polimorfica()

    def mensagem_polimorfica(self):
        print(f"{self.nome}, seu salário foi atualizado para R${self.salario:.2f}.")

class Gerente(Funcionario):
    def __init__(self, nome, dataContratacao, salario):
        super().__init__(nome, dataContratacao, salario)

    def aumentarSalario(self, percentual):
        anos_servico = (datetime.now() - self.dataContratacao).days // 365
        aumento_total = percentual + anos_servico
        super().aumentarSalario(aumento_total)

    def mensagem_polimorfica(self):
        print(f"{self.nome}, como gerente, seu salário foi ajustado considerando sua experiência e foi atualizado para R${self.salario:.2f}.")


funcionario = Funcionario("Carlos Silva", "15/04/2015", 3000.00)
print(f"Salário inicial do funcionário {funcionario.nome}: R${funcionario.salario:.2f}")
funcionario.aumentarSalario(10)
print("\n")

gerente = Gerente("Ana Pereira", "01/03/2010", 5000.00)
print(f"Salário inicial do gerente {gerente.nome}: R${gerente.salario:.2f}")
gerente.aumentarSalario(10)