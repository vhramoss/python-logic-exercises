class ContaBancaria:

    def __init__(self, titular, saldo_inicial):
        self.titular = titular
        self._saldo = saldo_inicial

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print(f'Valor R${valor:,.2f} adicionado ao seu saldo, total em conta: R${self._saldo:,.2f}')

        else:
            print('O valor do depósito deve ser positivo')

    def verificar_saldo(self):
        return self._saldo
    
    def sacar(self, valor):
        if valor > 0:
            if valor <= self._saldo:
                self._saldo -= valor
                return True
            else:
                print('Saldo insuficiente')
                return False
        else: 
            print('Digite um valor que não seja negativo')

class ContaCorrente(ContaBancaria):

    def __init__(self, titular, saldo_inicial=0.0, limite_cheque_especial=0.0):
        super().__init__(self, titular, saldo_inicial)
        self.limite = limite_cheque_especial

    def sacar(self,valor):
        limite_max_debito = -self.limite
        if valor <= 0:
            print("Erro: O valor do saque deve ser positivo.")
            return False
        saldo_final_previsto = self._saldo - valor
        if saldo_final_previsto >= limite_max_debito:
            self._saldo = saldo_final_previsto 
            print(f'Saque de R${valor:,.2f} realizado. Novo saldo: R${self._saldo:,.2f}')
            
            if self._saldo < 0:
                print("ATENÇÃO: Você está usando o Cheque Especial!")
            return True
            
        else:
            # Saque negado
            print(f'Erro: Saque de R${valor:,.2f} excede o limite de crédito.')
            disponivel = self._saldo + self.limite
            print(f'Você pode sacar no máximo mais R${disponivel:,.2f}.')
            return False
        
class Cliente:
    def __init__(self,nome,cpf,endereco):
        self.nome = nome
        self.cpf = cpf
        self.endereco = endereco

    def apresentar_dados(self):
        print(f'Dados do cliente:')
        print(f'Nome: {self.nome}')
        print(f'CPF: {self.cpf}')
        print(f'Endereço: {self.endereco}')