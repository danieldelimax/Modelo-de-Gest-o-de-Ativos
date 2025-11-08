# 🐍 Modelo de Gestão de Ativos Financeiros

Este projeto é uma demonstração de Programação Orientada a Objetos (POO) em Python, utilizando os princípios de Herança, Polimorfismo e Abstração para modelar e calcular o valor futuro de diferentes tipos de ativos.

## ⚙️ Funcionalidades

O sistema permite criar diferentes categorias de ativos (como Ações e Veículos) e aplicar regras específicas de valorização ou depreciação.

### Estrutura POO

* **Classe Abstrata (`Ativo`):** Define a interface obrigatória (o método `calcular_valor_futuro`), garantindo que todas as classes filhas sigam o mesmo contrato.
* **Herança:** As classes `Acao` e `Veiculo` herdam da classe base `Ativo`.
* **Polimorfismo:** O método `calcular_valor_futuro` se comporta de maneiras distintas em cada subclasse (valorização de 10% para Ações, depreciação de 15% para Veículos).
* **Encapsulamento:** Utiliza `@property` e `@setter` para proteger e controlar o acesso ao nome do ativo.

## 🚀 Como Executar

Basta executar o script Python diretamente.

```bash
python app.py 
ou 
python3 app.py