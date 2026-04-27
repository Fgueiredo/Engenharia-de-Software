# filepath: estatisticas.py

def calcular_estatisticas(numeros):
    """
    Calcula estatísticas básicas de uma lista de números.
    
    Args:
        numeros: Lista de números inteiros ou floats
        
    Returns:
        Tupla contendo (total, media, maximo, minimo)
    """
    if not numeros:
        raise ValueError("A lista não pode estar vazia")
    
    total = sum(numeros)
    media = total / len(numeros)
    maximo = max(numeros)
    minimo = min(numeros)
    
    return total, media, maximo, minimo


def main():
    """Função principal para testar as estatísticas."""
    numeros = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]
    
    total, media, maximo, minimo = calcular_estatisticas(numeros)
    
    print(f"Total: {total}")
    print(f"Média: {media}")
    print(f"Maior: {maximo}")
    print(f"Menor: {minimo}")


if __name__ == "__main__":
    main()