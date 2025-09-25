import numpy as np
import matplotlib.pyplot as plt

def runge_kutta(func, y0, t0, t_end, h):
    """
    Método de Runge-Kutta de 4ª ordem para resolver EDOs.
    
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
        k1 = h * func(t_values[i-1], y_values[i-1])
        k2 = h * func(t_values[i-1] + h/2, y_values[i-1] + k1/2)
        k3 = h * func(t_values[i-1] + h/2, y_values[i-1] + k2/2)
        k4 = h * func(t_values[i], y_values[i-1] + k3)
        
        y_values[i] = y_values[i-1] + (k1 + 2*k2 + 2*k3 + k4) / 6
    
    return t_values, y_values

# Definindo as equações diferenciais para os exercícios a e g
def eq_a(t, y):
    return 3 + t - y

def eq_g(t, y):
    return 3 * np.cos(t) - 2 * y

# Função para calcular a solução exata de cada equação (se disponível)
def sol_a(t):
    return t + 2 - np.exp(-t)  # Solução exata para y' = 3 + t - y, y(0) = 1

def sol_g(t):
    return (3/5) * np.cos(t) + (1/5) * np.sin(t) - (3/5) * np.exp(-2*t)  # Solução exata para y' = 3cos(t) - 2y, y(0) = 0

def plot_results(t_values, y_values, exact_values, label):
    plt.plot(t_values, y_values, label=f'Runge-Kutta: {label}')
    plt.plot(t_values, exact_values, label=f'Solução Exata: {label}', linestyle='dashed')

# Exemplo de uso
if __name__ == "__main__":
    # Exercício 2(a): y' = 3 + t - y, y(0) = 1
    t0, t_end, y0 = 0, 1, 1
    h_values = [0.5, 0.25, 0.1]
    
    for h in h_values:
        t_values, y_values = runge_kutta(eq_a, y0, t0, t_end, h)
        exact_values = sol_a(t_values)
        plot_results(t_values, y_values, exact_values, 'Exercício 2(a)')

    plt.legend()
    plt.title("Método de Runge-Kutta - Exercício 2(a)")
    plt.xlabel("t")
    plt.ylabel("y(t)")
    plt.show()
    
    # Exercício 2(g): y' = 3cos(t) - 2y, y(0) = 0
    y0 = 0
    for h in h_values:
        t_values, y_values = runge_kutta(eq_g, y0, t0, t_end, h)
        exact_values = sol_g(t_values)
        plot_results(t_values, y_values, exact_values, 'Exercício 2(g)')

    plt.legend()
    plt.title("Método de Runge-Kutta - Exercício 2(g)")
    plt.xlabel("t")
    plt.ylabel("y(t)")
    plt.show()
