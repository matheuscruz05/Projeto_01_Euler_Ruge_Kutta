import numpy as np

# Definindo as equações diferenciais para os exercícios c, f, a e g

def eq_c(t, y):
    return 2*y - 1

def eq_f(t, y):
    return 0.5 - t + 2*y

def eq_a(t, y):
    return 3 + t - y

def eq_g(t, y):
    return 3 * np.cos(t) - 2 * y

# Funções para calcular a solução exata de cada equação (se disponível)

def sol_c(t):
    return 0.5 * (1 + 3 * np.exp(2*t))  # Solução exata para y' = 2y - 1, y(0) = 2

def sol_f(t):
    return -0.5 * (t + 1 + np.exp(2*t))  # Solução exata para y' = 0.5 - t + 2y, y(0) = -1

def sol_a(t):
    return t + 2 - np.exp(-t)  # Solução exata para y' = 3 + t - y, y(0) = 1

def sol_g(t):
    return (3/5) * np.cos(t) + (1/5) * np.sin(t) - (3/5) * np.exp(-2*t)  # Solução exata para y' = 3cos(t) - 2y, y(0) = 0
