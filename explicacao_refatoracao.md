# Explicação do Código: Análise Estatística de Lista

## Código Original

```python
# filepath: refatoracao.py

def c(l):
    t=0
    for i in range(len(l)):
        t=t+l[i]
    m=t/len(l)
    mx=l[0]
    mn=l[0]
    for i in range(len(l)):
        if l[i]>mx:
            mx=l[i]
        if l[i]<mn:
            mn=l[i]
    return t,m,mx,mn

x=[23,7,45,2,67,12,89,34,56,11]
a,b,c2,d=c(x)
print("total:",a)
print("media:",b)
print("maior:",c2)
print("menor:",d)
```

---

## Explicação Linha a Linha

### Definição da Função

**Linha 2: `def c(l):`**
- Define uma função chamada `c` que recebe um parâmetro `l`
- `l` é uma lista de números que será analisada
- O nome curto `c` não é descritivo (deveria ser algo como `calcular_estatisticas`)

---

### Cálculo da Soma (Total)

**Linha 3: `t=0`**
- Inicializa a variável `t` (total) com valor 0
- Esta variável armazenará a soma de todos os elementos

**Linha 4: `for i in range(len(l)):`**
- Inicia um loop `for` que iterará sobre os índices da lista
- `len(l)` retorna o tamanho da lista
- `range(len(l))` gera uma sequência de 0 até o tamanho da lista - 1

**Linha 5: `t=t+l[i]`**
- A cada iteração, adiciona o valor do elemento na posição `i` ao total
- `l[i]` acessa o elemento da lista no índice `i`
- Equivalente a `t += l[i]`

---

### Cálculo da Média

**Linha 6: `m=t/len(l)`**
- Calcula a média aritmética
- Divide o total `t` pelo número de elementos `len(l)`
- Armazena o resultado na variável `m` (média)

---

### Inicialização de Máximo e Mínimo

**Linha 7: `mx=l[0]`**
- Inicializa a variável `mx` (máximo) com o primeiro elemento da lista
- Assume que o primeiro elemento é o maior inicialmente

**Linha 8: `mn=l[0]`**
- Inicializa a variável `mn` (mínimo) com o primeiro elemento da lista
- Assume que o primeiro elemento é o menor inicialmente

---

### Loop para Encontrar Máximo e Mínimo

**Linha 9: `for i in range(len(l)):`**
- Segundo loop `for` que iterará sobre todos os índices da lista
- Este loop encontra o maior e menor valor

**Linha 10: `if l[i]>mx:`**
- Verifica se o elemento atual é maior que o máximo atual
- Se for maior, atualiza o valor de `mx`

**Linha 11: `mx=l[i]`**
- Atribui o novo valor máximo à variável `mx`

**Linha 12: `if l[i]<mn:`**
- Verifica se o elemento atual é menor que o mínimo atual
- Se for menor, atualiza o valor de `mn`

**Linha 13: `mn=l[i]`**
- Atribui o novo valor mínimo à variável `mn`

---

### Retorno da Função

**Linha 14: `return t,m,mx,mn`**
- Retorna 4 valores: total, média, máximo e mínimo
- Python permite retornar múltiplos valores como uma tupla

---

### Dados de Teste

**Linha 16: `x=[23,7,45,2,67,12,89,34,56,11]`**
- Cria uma lista `x` com 10 números para testar a função
- Números: 23, 7, 45, 2, 67, 12, 89, 34, 56, 11

---

### Chamada da Função

**Linha 17: `a,b,c2,d=c(x)`**
- Chama a função `c` passando a lista `x`
- Desempacota os 4 valores retornados em variáveis:
  - `a` = total
  - `b` = média
  - `c2` = máximo (não pode usar `c` pois é palavra reservada)
  - `d` = mínimo

---

### Impressão dos Resultados

**Linha 18: `print("total:",a)`**
- Imprime o valor total com uma mensagem descritiva

**Linha 19: `print("media:",b)`**
- Imprime o valor da média com uma mensagem descritiva

**Linha 20: `print("maior:",c2)`**
- Imprime o valor máximo com uma mensagem descritiva

**Linha 21: `print("menor:",d)`**
- Imprime o valor mínimo com uma mensagem descritiva

---

## Resultado da Execução

```
total: 346
media: 34.6
maior: 89
menor: 2
```

---

## Problemas do Código

| Problema | Descrição |
|----------|-----------|
| Nomes não descritivos | `c`, `l`, `t`, `m`, `mx`, `mn`, `a`, `b`, `c2`, `d` são difíceis de entender |
| Duplicação de loop | O código faz dois loops separados (um para soma, outro para max/min) |
| Variável `c2` | Usa `c2` porque `c` é palavra reservada em Python |
| Sem documentação | Não há docstring explicando o que a função faz |

---

## Versão Refatorada Sugerida

```python
def calcular_estatisticas(numeros):
    """Calcula estatísticas básicas de uma lista de números."""
    total = sum(numeros)
    media = total / len(numeros)
    maximo = max(numeros)
    minimo = min(numeros)
    return total, media, maximo, minimo

dados = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]
total, media, maximo, minimo = calcular_estatisticas(dados)

print(f"Total: {total}")
print(f"Média: {media}")
print(f"Maior: {maximo}")
print(f"Menor: {minimo}")
```

---

## Complexidade

- **Tempo:** O(n) - percorre a lista uma vez (versão otimizada)
- **Espaço:** O(1) - usa espaço constante