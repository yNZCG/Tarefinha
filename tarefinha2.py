import time
import threading
import os

def soma_chunk(lista_completa, inicio, fim, resultados, index):
    resultados[index] = sum(lista_completa[inicio:fim])

def executar_experimento():
    # --- LOGICA PARA LOCALIZAR O ARQUIVO NA MESMA PASTA DO SCRIPT ---
    diretorio_do_script = os.path.dirname(os.path.abspath(__file__))
    nome_arquivo = "numero2.txt"
    caminho_completo = os.path.join(diretorio_do_script, nome_arquivo)

    # Verifica se o arquivo realmente existe antes de abrir
    if not os.path.exists(caminho_completo):
        print(f"ERRO CRÍTICO: O arquivo '{nome_arquivo}' não foi encontrado!")
        print(f"Ele deveria estar em: {diretorio_do_script}")
        print("Verifique se o nome do arquivo não está como 'numero2.txt.txt'")
        return

    print(f"Lendo arquivo: {caminho_completo}...")
    
    # Carregando os 10 milhões de números
    with open(caminho_completo, 'r') as f:
        dados = [int(line.strip()) for line in f]
    
    total_elementos = len(dados)
    configs_threads = [1, 2, 4, 8, 12]

    print(f"\n{'Threads':<10} | {'Soma Total':<12} | {'Tempo (s)':<10} | {'Status'}")
    print("-" * 55)

    # Guarda o tempo da execução serial (1 thread) para calcular Speedup depois
    tempo_serial = 0

    for num_threads in configs_threads:
        resultados_parciais = [0] * num_threads
        threads = []
        chunk_size = total_elementos // num_threads

        start_time = time.time()

        for i in range(num_threads):
            inicio = i * chunk_size
            # A última thread pega até o fim da lista (evita erro de arredondamento)
            fim = total_elementos if i == num_threads - 1 else (i + 1) * chunk_size
            
            t = threading.Thread(target=soma_chunk, args=(dados, inicio, fim, resultados_parciais, i))
            threads.append(t)
            t.start()

        for t in threads:
            t.join()

        soma_final = sum(resultados_parciais)
        tempo_total = time.time() - start_time
        
        if num_threads == 1: tempo_serial = tempo_total
        
        status = "CORRETO" if soma_final == 5384 else "FALHA"
        print(f"{num_threads:<10} | {soma_final:<12} | {tempo_total:.4f}s  | {status}")

if __name__ == "__main__":
    executar_experimento()