from classes import Veiculo, Acao

if __name__ == '__main__':
    acao = Acao("Ação 1", 150.00)
    veiculo = Veiculo("Veiculo 1", 20000.00)

    print(f"Ativo: {acao._nome} - Valor futuro para ação em 5 anos: R${acao.calcular_valor_futuro(5):.2f}")
    print(f"Ativo: {veiculo._nome} - Valor futuro para veiculo em 5 anos: R${veiculo.calcular_valor_futuro(5):.2f}")
