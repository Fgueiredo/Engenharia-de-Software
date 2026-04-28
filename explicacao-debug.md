# Depuração do Código: debug.py

## Erros Encontrados e Correções

| # | Linha Original | Erro | Correção |
|---|----------------|------|----------|
| 1 | `item1 = float(input(Preço do item 1? ))` | Faltavam aspas na string | `item1 = float(input("Preço do item 1? "))` |
| 2 | `print(" Item 2: R$ {total_item2:.2f}")` | Faltava `f` antes das aspas | `print(f" Item 2: R$ {total_item2:.2f}")` |
| 3 | `desconto_cupom = (input(...))` | Retornava string, não número | `desconto_cupom = float(input(...))` |
| 4 | `if desconto_cupom > 0:` + linha seguinte | Falta indentação no print | Adicionar 4 espaços antes do `print` |

---

## Detalhamento dos Erros

### Erro 1: String sem aspas (Linha 5)

**Código original:**
```python
item1 = float(input(Preço do item 1? ))
```

**Problema:** O texto "Preço do item 1?" deveria estar entre aspas para ser uma string válida.

**Correção:**
```python
item1 = float(input("Preço do item 1? "))
```

---

### Erro 2: F-string malformada (Linha 27)

**Código original:**
```python
print(" Item 2:        R$ {total_item2:.2f}")
```

**Problema:** Faltava o prefixo `f` antes das aspas para indicar que é uma f-string (permite interpolação de variáveis).

**Correção:**
```python
print(f" Item 2:        R$ {total_item2:.2f}")
```

---

### Erro 3: Tipo de dado incorreto (Linha 21)

**Código original:**
```python
desconto_cupom = (input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
```

**Problema:** A função `input()` retorna uma string. Ao tentar fazer `desconto_cupom / 100`, ocorreria um erro de tipo (não se pode dividir string por número).

**Correção:**
```python
desconto_cupom = float(input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
```

---

### Erro 4: Indentação incorreta (Linha 33)

**Código original:**
```python
if desconto_cupom > 0: 
print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```

**Problema:** O `print` dentro do bloco `if` estava sem indentação, o que causaria um erro de sintaxe em Python (bloco de código mal definido).

**Correção:**
```python
if desconto_cupom > 0:
    print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```

---

## Código Corrigido

```python
# filepath: debug.py

# ENTRADA DE DADOS
cliente = input("Qual é seu nome? ")

qtd1 = int(input("Quantidade do item 1: "))
item1 = float(input("Preço do item 1? "))

qtd2 = int(input("Quantidade do item 2: "))
item2 = float(input("Preço do item 2? "))

qtd3 = int(input("Quantidade do item 3: "))
item3 = float(input("Preço do item 3? "))

# CÁLCULOS DOS ITENS
total_item1 = qtd1 * item1
total_item2 = qtd2 * item2
total_item3 = qtd3 * item3

subtotal = total_item1 + total_item2 + total_item3
imposto = subtotal * 0.10

# DESCONTO
desconto_cupom = float(input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
desconto = subtotal * (desconto_cupom / 100)

# TOTAL FINAL
total = subtotal + imposto - desconto

# EXIBIÇÃO
linha = "=" * 31
separador = "-" * 31

print(linha)
print(f" Cliente: {cliente}")
print(linha)
print(f" Item 1:        R$ {total_item1:.2f}")
print(f" Item 2:        R$ {total_item2:.2f}")
print(f" Item 3:        R$ {total_item3:.2f}")
print(separador)
print(f" Subtotal:      R$ {subtotal:.2f}")
print(f" Imposto (10%): R$ {imposto:.2f}")

if desconto_cupom > 0:
    print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")

print(linha)
print(f" TOTAL:         R$ {round(total, 2):.2f}")
print(linha)
```

---

## Resumo dos Tipos de Erro

| Tipo de Erro | Quantidade |
|--------------|------------|
| Sintaxe (aspas faltantes) | 1 |
| Sintaxe (f-string malformada) | 1 |
| Tipo de dado (string → float) | 1 |
| Indentação | 1 |
| **Total** | **4 erros** |