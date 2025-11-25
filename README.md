# 🎮 Inventory System – Gamer CLI (Python)

Este projeto é um **Simulador de Inventário Gamer**, desenvolvido em Python, utilizando **POO + 3 Padrões de Projeto (Factory, Strategy e Singleton)**.  
Interface totalmente em **modo gamer**, colorida e estilizada com ASCII ART.

## 🚀 Funcionalidades
- Adicionar itens ao inventário  
- Suporte a: **Weapon, Armor, Potion**  
- Aplicação de estratégias de preço:
  - Normal  
  - Desconto  
  - Premium  
- Listagem dos itens do inventário com formatação gamer  
- Gerenciamento centralizado (Singleton)

## 🧠 Conceitos de POO Aplicados
### ✔ Herança  
`Weapon`, `Armor` e `Potion` herdam de `Item`.

### ✔ Sobreposição de métodos  
Cada classe filho sobrescreve `__str__()` exibindo seus atributos exclusivos.

### ✔ Polimorfismo  
`InventoryManager` armazena objetos genéricos do tipo `Item`, mas cada um exibe comportamento próprio via polimorfismo.

### ✔ Estrutura Genérica (array de referência)  
O inventário armazena todos os itens em uma lista genérica:  
```python
self.items = []
