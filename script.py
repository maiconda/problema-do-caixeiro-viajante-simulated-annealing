import math
import random

# --- Passo 1: Definir a representação das Cidades e da Rota ---

# Função para calcular o custo total de uma rota usando uma matriz de distâncias
def calcular_custo_rota(rota, matriz_distancias):
    """Calcula o comprimento total de uma rota usando uma matriz de adjacência."""
    distancia_total = 0
    # Itera por todas as cidades na rota, somando a distância entre a cidade atual e a próxima
    for i in range(len(rota)):
        cidade_atual = rota[i]
        # Para a última cidade, a próxima é a cidade inicial para fechar o ciclo
        cidade_proxima = rota[(i + 1) % len(rota)]
        distancia_total += matriz_distancias[cidade_atual][cidade_proxima]
    return distancia_total

# --- Passo 2: Definir a geração de "vizinhos" ---

def gerar_vizinho(rota):
    """
    Gera uma rota vizinha trocando a posição de duas cidades aleatórias.
    Este é um método comum chamado '2-opt swap'.
    """
    nova_rota = rota[:]  # Cria uma cópia da rota atual
    
    # Escolhe dois índices aleatórios distintos para trocar
    idx1, idx2 = random.sample(range(len(nova_rota)), 2)
    
    # Troca as cidades nas posições escolhidas
    nova_rota[idx1], nova_rota[idx2] = nova_rota[idx2], nova_rota[idx1]
    
    return nova_rota

# --- Passo 3: Implementar o Algoritmo Simulated Annealing ---

def simulated_annealing(matriz_distancias, temp_inicial, temp_minima, taxa_resfriamento):
    """
    Executa o algoritmo Simulated Annealing para resolver o Problema do Caixeiro Viajante.
    
    :param matriz_distancias: Matriz de adjacência com as distâncias entre as cidades.
    :param temp_inicial: A temperatura inicial do sistema.
    :param temp_minima: A temperatura final (critério de parada).
    :param taxa_resfriamento: Fator pelo qual a temperatura é diminuída (ex: 0.99).
    :return: A melhor rota encontrada e seu custo.
    """
    
    # 1. Gera uma solução (rota) inicial aleatória
    num_cidades = len(matriz_distancias)
    rota_atual = list(range(num_cidades))
    random.shuffle(rota_atual)
    
    # Inicia a melhor rota e o melhor custo com a solução inicial
    melhor_rota = rota_atual
    melhor_custo = calcular_custo_rota(melhor_rota, matriz_distancias)
    
    # Define a temperatura atual
    temp_atual = temp_inicial
    
    print(f"Custo inicial (rota aleatória): {melhor_custo:.2f}")

    # 2. Loop principal do algoritmo: continua enquanto a temperatura estiver acima do mínimo
    while temp_atual > temp_minima:
        # 3. Gera uma solução vizinha
        rota_vizinha = gerar_vizinho(rota_atual)
        
        # 4. Calcula o custo da rota atual e da vizinha
        custo_atual = calcular_custo_rota(rota_atual, matriz_distancias)
        custo_vizinho = calcular_custo_rota(rota_vizinha, matriz_distancias)
        
        # 5. Calcula a diferença de custo (delta)
        delta_custo = custo_vizinho - custo_atual
        
        # 6. Decide se aceita a nova solução
        # Se a vizinha for melhor (delta < 0), aceita sempre.
        # Se for pior (delta >= 0), aceita com uma probabilidade baseada na temperatura.
        if delta_custo < 0 or random.random() < math.exp(-delta_custo / temp_atual):
            rota_atual = rota_vizinha
        
        # Atualiza a melhor rota encontrada até agora, se a rota atual for melhor
        custo_atual_global = calcular_custo_rota(rota_atual, matriz_distancias)
        if custo_atual_global < melhor_custo:
            melhor_rota = rota_atual
            melhor_custo = custo_atual_global
        
        # 7. Resfria a temperatura
        temp_atual *= taxa_resfriamento
        
    return melhor_rota, melhor_custo

# --- Passo 4: Execução do Programa ---

if __name__ == "__main__":
    # Define a matriz de distâncias entre as cidades
    # distancias[i][j] é a distância da cidade i para a cidade j
    distancias = [
        [0, 12, 3, 23, 1],
        [12, 0, 9, 18, 3],
        [3, 9, 0, 89, 56],
        [23, 18, 89, 0, 45],
        [1, 3, 56, 45, 0]
    ]
    
    # Parâmetros do Simulated Annealing
    # Estes valores podem ser ajustados para melhorar o resultado
    TEMPERATURA_INICIAL = 1000
    TEMPERATURA_MINIMA = 1
    TAXA_DE_RESFRIAMENTO = 0.99 # Ajustado para um problema menor

    print("Iniciando a otimização com Simulated Annealing...")
    
    # Executa o algoritmo
    rota_otimizada, custo_final = simulated_annealing(
        matriz_distancias=distancias,
        temp_inicial=TEMPERATURA_INICIAL,
        temp_minima=TEMPERATURA_MINIMA,
        taxa_resfriamento=TAXA_DE_RESFRIAMENTO
    )

    print("\n--- Otimização Concluída ---")
    print(f"Melhor custo encontrado: {custo_final:.2f}")
    print(f"Melhor rota (ordem de visita das cidades por índice):")
    print(rota_otimizada)

