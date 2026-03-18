import time
import threading
import os

def soma_segmento(caminho_arquivo, inicio_linha, fim_linha, resultados, index):
    """Soma um intervalo específico de linhas do arquivo."""
    soma_local = 0
    with open(caminho_arquivo, 'r') as f:
        for i, linha in enumerate(f):
            if i >= inicio_linha and i < fim_linha:
                try:
                    soma_local += int(linha.strip())
                except ValueError:
                    continue
            if i >= fim_linha:
                break
    resultados[index] = soma_local

def contar_linhas(caminho_arquivo):
    """Conta o total de linhas para dividir entre as threads."""
    with open(caminho_arquivo, 'rb') as f:
        return sum(1 for _ in f)

def executar_experimento(nome_arquivo, num_threads):
    # Caminho completo para evitar erro de "Arquivo não encontrado"
    diretorio_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_completo = os.path.join(diretorio_atual, nome_arquivo)

    if not os.path.exists(caminho_completo):
        print(f"ERRO: O arquivo '{nome_arquivo}' não está na pasta: {diretorio_atual}")
        return None, 0

    print(f"--- Iniciando teste com {num_threads} thread(s) no arquivo {nome_arquivo} ---")
    
    total_linhas = contar_linhas(caminho_completo)
    resultados_parciais = [0] * num_threads
    threads = []
    chunk = total_linhas // num_threads

    start_time = time.time()

    if num_threads == 1:
        # Versão Serial simples
        with open(caminho_completo, 'r') as f:
            resultado_final = sum(int(line) for line in f)
    else:
        # Versão Paralela
        for i in range(num_threads):
            inicio = i * chunk
            fim = total_linhas if i == num_threads - 1 else (i + 1) * chunk
            t = threading.Thread(target=soma_segmento, args=(caminho_completo, inicio, fim, resultados_parciais, i))
            threads.append(t)
            t.start()

        for t in threads:
            t.join()
        resultado_final = sum(resultados_parciais)

    tempo_total = time.time() - start_time
    return resultado_final, tempo_total

# --- EXECUÇÃO ---
arquivo_alvo = "numero1.txt"  # CERTIFIQUE-SE QUE ESTE NOME ESTÁ CORRETO
configs = [1, 2, 4, 8, 12]

for t in configs:
    res, tempo = executar_experimento(arquivo_alvo, t)
    if res is not None:
        print(f"Resultado: {res} | Tempo: {tempo:.4f}s\n")