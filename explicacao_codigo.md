# Explicação do Código: Verificador de Números Primos

## Código Completo

```python
# filepath: verificar_primo.py

def verificar_primo(n):
    """
    Verifica se um número é primo.
    
    Args:
        n: Número inteiro a ser verificado
        
    Returns:
        True se o número for primo, False caso contrário
    """
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    
    return True


# Testes
if __name__ == "__main__":
    numeros = [1, 2, 3, 4, 5, 17, 18, 19, 20, 97]
    
    for num in numeros:
        resultado = verificar_primo(num)
        print(f"{num} é primo? {resultado}")
```

---

## Explicação Linha a Linha

### Definição da Função

**Linha 3: `def verificar_primo(n):`**
- Define uma função chamada `verificar_primo` que recebe um parâmetro `n`
- `n` é o número que será verificado se é primo

---

### Docstring (Documentação)

**Linhas 4-11: O bloco de texto entre `"""`**
- Documentação da função
- Explica o que a função faz, quais parâmetros aceita e o que retorna
- Ajuda outros desenvolvedores a entender o propósito da função

---

### Primeira Verificação

**Linha 13: `if n < 2:`**
- Verifica se o número é menor que 2
- Números menores que 2 (0 e 1) não são considerados primos por definição

**Linha 14: `return False`**
- Retorna `False` se a condição anterior for verdadeira
- O número não é primo

---

### Segunda Verificação

**Linha 16: `if n == 2:`**
- Verifica se o número é exatamente igual a 2

**Linha 17: `return True`**
- Retorna `True` porque 2 é o único número par que é primo

---

### Terceira Verificação

**Linha 19: `if n % 2 == 0:`**
- Usa o operador módulo (`%`) para verificar se o número é divisível por 2
- `n % 2` retorna o resto da divisão de `n` por 2
- Se o resto for 0, o número é par

**Linha 20: `return False`**
- Retorna `False` para qualquer número par maior que 2
- Números pares (exceto 2) não são primos

---

### Loop de Verificação

**Linha 22: `for i in range(3, int(n ** 0.5) + 1, 2):`**
- Inicia um loop `for` para verificar divisores ímpares
- `range(3, int(n ** 0.5) + 1, 2)` gera números ímpares a partir de 3
- `int(n ** 0.5) + 1` calcula a raiz quadrada de `n` (arredondada para cima)
- **Otimização:** Não é necessário verificar divisores maiores que a raiz quadrada

**Exemplo:** Para n = 17:
- Raiz quadrada ≈ 4.12 → int(4.12) + 1 = 5
- O loop verifica: 3, 5

---

### Verificação de Divisibilidade

**Linha 23: `if n % i == 0:`**
- Verifica se `n` é divisível por `i` (o divisor atual do loop)
- Se o resto for 0, significa que `n` tem um divisor além de 1 e ele mesmo

**Linha 24: `return False`**
- Retorna `False` porque encontramos um divisor
- O número não é primo

---

### Retorno Final

**Linha 26: `return True`**
- Se o código chegou até aqui, nenhuma das condições anteriores foi satisfeita
- Isso significa que o número não tem divisores além de 1 e ele mesmo
- Portanto, o número é primo e retorna `True`

---

### Bloco de Testes

**Linha 29: `# Testes`**
- Comentário indicando a seção de testes

**Linha 31: `if __name__ == "__main__":`**
- Verifica se o arquivo está sendo executado diretamente
- Permite que o código de teste seja executado apenas quando o arquivo é rodado
- Se o arquivo for importado como módulo, os testes não serão executados

**Linha 32: `numeros = [1, 2, 3, 4, 5, 17, 18, 19, 20, 97]`**
- Cria uma lista com números para testar a função
- Inclui primos (2, 3, 5, 17, 19, 97) e não primos (1, 4, 18, 20)

**Linha 34: `for num in numeros:`**
- Loop que itera sobre cada número da lista

**Linha 35: `resultado = verificar_primo(num)`**
- Chama a função `verificar_primo` passando cada número
- Armazena o resultado (True ou False) na variável `resultado`

**Linha 36: `print(f"{num} é primo? {resultado}")`**
- Imprime o resultado formatado
- Usa f-string para inserir variáveis diretamente no texto

---

## Resumo do Algoritmo

| Passo | O que faz |
|-------|-----------|
| 1 | Verifica se n < 2 → não é primo |
| 2 | Verifica se n == 2 → é primo |
| 3 | Verifica se n é par → não é primo |
| 4 | Loop pelos ímpares até √n |
| 5 | Se encontrar divisor → não é primo |
| 6 | Se não encontrar → é primo |

---

## Complexidade

- **Tempo:** O(√n) - porque verificamos apenas até a raiz quadrada
- **Espaço:** O(1) - usamos apenas espaço constante