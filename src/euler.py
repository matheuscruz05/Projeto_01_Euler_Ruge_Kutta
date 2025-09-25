import numpy as np
import matplotlib.pyplot as plt

def euler(func, y0, t0, t_end, h):
    """
    Método de Euler para resolver EDOs.
    
    Parameters:
    - func: função que representa a equação diferencial.
    - y0: condição inicial para y.
    - t0: valor inicial de t.
    - t_end: valor final de t.
    - h: passo fixo para a integração.
    
    Returns:
    - t_values: array de valores de t.
    - y_values: array de valores de y aproximados.
    """
    t_values = np.arange(t0, t_end + h, h)
    y_values = np.zeros(len(t_values))
    y_values[0] = y0
    
    for i in range(1, len(t_values)):
        y_values[i] = y_values[i-1] + h * func(t_values[i-1], y_values[i-1])
    
    return t_values, y_values

# Função para implementar o Método de Euler Aprimorado (Heun)
def euler_aprimorado(func, y0, t0, t_end, h):
    """
    Método de Euler Aprimorado (Heun) para resolver EDOs.
    
    Parameters:
    - func: função que representa a equação diferencial.
    - y0: condição inicial para y.
    - t0: valor inicial de t.
    - t_end: valor final de t.
    - h: passo fixo para a integração.
    
    Returns:
    - t_values: array de valores de t.
    - y_values: array de valores de y aproximados.
    """
    t_values = np.arange(t0, t_end + h, h)
    y_values = np.zeros(len(t_values))
    y_values[0] = y0
    
    for i in range(1, len(t_values)):
        # Calculando o valor de y no próximo ponto
        k1 = func(t_values[i-1], y_values[i-1])
        k2 = func(t_values[i-1] + h, y_values[i-1] + h * k1)
        y_values[i] = y_values[i-1] + (h / 2) * (k1 + k2)
    
    return t_values, y_values

# Definindo as equações diferenciais para os exercícios c e f
def eq_c(t, y):
    return 2*y - 1

def eq_f(t, y):
    return 0.5 - t + 2*y

# Função para calcular a solução exata de cada equação (se disponível)
def sol_c(t):
    return 0.5 * (1 + 3 * np.exp(2*t))  # Solução exata para y' = 2y - 1, y(0) = 2

def sol_f(t):
    return -0.5 * (t + 1 + np.exp(2*t))  # Solução exata para y' = 0.5 - t + 2y, y(0) = -1

def plot_results(t_values, y_values, exact_values, label):
    plt.plot(t_values, y_values, label=f'Euler: {label}')
    plt.plot(t_values, exact_values, label=f'Solução Exata: {label}', linestyle='dashed')

# Exemplo de uso
if __name__ == "__main__":
    # Exercício 1(c): y' = 2y - 1, y(0) = 2
    t0, t_end, y0 = 0, 0.5, 2
    h_values = [0.1, 0.05, 0.01]
    
    for h in h_values:
        t_values, y_values = euler(eq_c, y0, t0, t_end, h)
        exact_values = sol_c(t_values)
        plot_results(t_values, y_values, exact_values, f'Exercício 1(c) h={h}')

    plt.legend()
    plt.title("Método de Euler - Exercício 1(c)")
    plt.xlabel("t")
    plt.ylabel("y(t)")
    plt.show()
    
    # Exercício 1(f): y' = 0.5 - t + 2y, y(0) = -1
    y0 = -1
    for h in h_values:
        t_values, y_values = euler(eq_f, y0, t0, t_end, h)
        exact_values = sol_f(t_values)
        plot_results(t_values, y_values, exact_values, f'Exercício 1(f) h={h}')

    plt.legend()
    plt.title("Método de Euler - Exercício 1(f)")
    plt.xlabel("t")
    plt.ylabel("y(t)")
    plt.show()

    # Resolução Aprimorada de Euler para Exercício 1(c)
    t_values, y_values_aprimado_c = euler_aprimorado(eq_c, y0, t0, t_end, 0.1)
    exact_values_c = sol_c(t_values)
    plot_results(t_values, y_values_aprimado_c, exact_values_c, 'Exercício 1(c) - Euler Aprimorado h=0.1')
    plt.legend()
    plt.title('Método de Euler Aprimorado - Exercício 1(c) h=0.1')
    plt.xlabel('t')
    plt.ylabel('y(t)')
    plt.show()

    # Resolução Aprimorada de Euler para Exercício 1(f)
    t_values, y_values_aprimado_f = euler_aprimorado(eq_f, y0, t0, t_end, 0.1)
    exact_values_f = sol_f(t_values)
    plot_results(t_values, y_values_aprimado_f, exact_values_f, 'Exercício 1(f) - Euler Aprimorado h=0.1')
    plt.legend()
    plt.title('Método de Euler Aprimorado - Exercício 1(f) h=0.1')
    plt.xlabel('t')
    plt.ylabel('y(t)')
    plt.show()
