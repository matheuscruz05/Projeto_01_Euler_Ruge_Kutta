import matplotlib.pyplot as plt
import numpy as np

def plot_results(t_values, y_values, exact_values, label):
    """
    Função para plotar gráficos comparando as soluções numéricas e exatas.
    
    Parameters:
    - t_values: array de valores de t.
    - y_values: array de valores de y aproximados.
    - exact_values: array de valores das soluções exatas.
    - label: rótulo para o gráfico, informando qual exercício.
    """
    plt.plot(t_values, y_values, label=f'Solução Numérica: {label}')
    plt.plot(t_values, exact_values, label=f'Solução Exata: {label}', linestyle='dashed')

def save_results_to_csv(t_values, y_values, exact_values, filename="resultados.csv"):
    """
    Função para salvar os resultados em formato CSV.
    
    Parameters:
    - t_values: array de valores de t.
    - y_values: array de valores de y aproximados.
    - exact_values: array de valores das soluções exatas.
    - filename: nome do arquivo CSV de saída.
    """
    import csv
    with open(filename, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['t', 'Solução Numérica', 'Solução Exata'])
        for t, y, exact in zip(t_values, y_values, exact_values):
            writer.writerow([t, y, exact])
    print(f"Resultados salvos em {filename}")

def show_plots():
    """
    Função para mostrar os gráficos gerados.
    """
    plt.legend()
    plt.xlabel("t")
    plt.ylabel("y(t)")
    plt.show()
