class cliente:
    def __init__(self,nome,cpf):
        
        self.__nome = str(nome)
        self.__cpf = str(cpf)

    def get_nome(self):
        return self.__nome
    
    def get_cpf(self):
        return self.__cpf

class contabancaria:
    def __init__(self,numero_conta,saldo,titular):
        
        self.__numero_conta = int(numero_conta)
        self.__saldo = float(saldo)
        self.__titular = titular
    
    def depositar(self,valor):
        if valor > 0:
            self.__saldo += valor
            print(f'Depósito de R$ {valor:.2f} realizado com sucesso.')
        else:
            print('Erro: O valor do depósito deve ser positivo.')

    def sacar(self,valor):
        if 0 < valor <= self.__saldo:
            self.__saldo -= valor
            print(f'Saque de R$ {valor:.2f} realizado com sucesso.')
        else:
            print('Erro: Você não possui esse valor de saldo.')
    
    
    
    
    def get_saldo(self):  
        return self.__saldo
    
    def consultar_saldo(self):
        saldo_atual = self.__saldo
        print(f'Seu saldo atual é de {saldo_atual:.2f}')