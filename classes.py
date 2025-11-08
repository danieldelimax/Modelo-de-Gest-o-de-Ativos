from abc import ABC, abstractmethod

#Criação do erro personalizado
class ErroClasseErrada(Exception):
    pass

#Classe mãe
class Ativo(ABC):
    def __init__(self, nome: str):
        self._nome = nome

    @abstractmethod
    def calcular_valor_futuro(self, n_anos: int):
        raise ErroClasseErrada("ERRO: Implementação disponível somente para classes filhas.")
    
    @property
    def nome(self):
        return self._nome
    
    @nome.setter
    def nome(self, novo_nome: str):
        if novo_nome != "":
            self._nome = novo_nome

#Subclasse
class Acao(Ativo):
    def __init__(self, nome: str, preco_atual: float):
        super().__init__(nome)
        self.preco_atual = preco_atual

    def calcular_valor_futuro(self, n_anos: int):
        valor_futuro = self.preco_atual * (1 + 0.1) ** n_anos
        return valor_futuro
    
#Subclasse
class Veiculo(Ativo):
    def __init__(self, nome: str, valor_compra: float):
        super().__init__(nome)
        self.valor_compra = valor_compra
    
    def calcular_valor_futuro(self, n_anos: int):
        valor_futuro = self.valor_compra * (1 - 0.15) ** n_anos
        return valor_futuro
