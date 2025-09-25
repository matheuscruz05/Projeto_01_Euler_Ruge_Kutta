import numpy as np
import matplotlib.pyplot as plt
from src.euler import euler, euler_aprimorado
from src.runge_kutta import runge_kutta
from src.equacoes import eq_c, eq_f, eq_a, eq_g, sol_c, sol_f, sol_a, sol_g
from src.graficos import plot_results

# Função para salvar os gráficos na pasta 'dados'
def save_plot(fig, filename):
    fig.savefig(f'dados/{filename}')
    print(f'Gráfico salvo como {filename}')

# Exercício 1(c): Método de Euler
t0, t_end, y0_c = 0, 0.5, 2
h_values = [0.1, 0.05, 0.01]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))  # Cria dois gráficos lado a lado

# Gerar a solução exata uma vez e plotá-la no segundo gráfico
exact_values_c = sol_c(np.arange(t0, t_end + 0.01, 0.01))  # Solução exata calculada uma vez
ax2.plot(np.arange(t0, t_end + 0.01, 0.01), exact_values_c, label="Solução Exata", linestyle='dashed')  # Plotar solução exata uma vez
ax2.set_title("Solução Exata - Exercício 1(c)")
ax2.set_xlabel('t')
ax2.set_ylabel('y(t)')
ax2.legend()

# Gerar soluções numéricas para os três valores de h no primeiro gráfico
for h in h_values:
    t_values, y_values_c = euler(eq_c, y0_c, t0, t_end, h)
    ax1.plot(t_values, y_values_c, label=f'Solução Numérica: h={h}')

ax1.set_title("Método de Euler - Exercício 1(c) (todas as soluções)")
ax1.set_xlabel('t')
ax1.set_ylabel('y(t)')
ax1.legend()

# Salvar a imagem com os dois gráficos lado a lado
save_plot(fig, 'exercicio_1c_todas_solucoes_comparacao.png')  # Salvar gráfico para o exercício 1(c)

# Exercício 1(f): Método de Euler
y0_f = -1
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

# Gerar a solução exata uma vez e plotá-la no segundo gráfico
exact_values_f = sol_f(np.arange(t0, t_end + 0.01, 0.01))  # Solução exata calculada uma vez
ax2.plot(np.arange(t0, t_end + 0.01, 0.01), exact_values_f, label="Solução Exata", linestyle='dashed')  # Plotar solução exata uma vez
ax2.set_title("Solução Exata - Exercício 1(f)")
ax2.set_xlabel('t')
ax2.set_ylabel('y(t)')
ax2.legend()

# Gerar soluções numéricas para os três valores de h no primeiro gráfico
for h in h_values:
    t_values, y_values_f = euler(eq_f, y0_f, t0, t_end, h)
    ax1.plot(t_values, y_values_f, label=f'Solução Numérica: h={h}')

ax1.set_title("Método de Euler - Exercício 1(f) (todas as soluções)")
ax1.set_xlabel('t')
ax1.set_ylabel('y(t)')
ax1.legend()

# Salvar a imagem com os dois gráficos lado a lado
save_plot(fig, 'exercicio_1f_todas_solucoes_comparacao.png')  # Salvar gráfico para o exercício 1(f)

# Exercício 1(c): Método de Euler Aprimorado
t0, t_end, y0_c = 0, 0.5, 2
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))  # Cria dois gráficos lado a lado

# Gerar a solução numérica com Euler Aprimorado (h=0.1) no primeiro gráfico
t_values, y_values_aprimado_c = euler_aprimorado(eq_c, y0_c, t0, t_end, 0.1)
ax1.plot(t_values, y_values_aprimado_c, label="Solução Numérica: Euler Aprimorado h=0.1")
ax1.set_title("Método de Euler Aprimorado - Exercício 1(c) h=0.1")
ax1.set_xlabel('t')
ax1.set_ylabel('y(t)')
ax1.legend()

# Gerar a solução exata uma vez e plotá-la no segundo gráfico
exact_values_c = sol_c(np.arange(t0, t_end + 0.01, 0.01))  # Solução exata calculada uma vez
ax2.plot(np.arange(t0, t_end + 0.01, 0.01), exact_values_c, label="Solução Exata", linestyle='dashed')  # Plotar solução exata
ax2.set_title("Solução Exata - Exercício 1(c)")
ax2.set_xlabel('t')
ax2.set_ylabel('y(t)')
ax2.legend()

# Salvar a imagem com os dois gráficos lado a lado
save_plot(fig, 'exercicio_1c_h0.1_aprimado_comparacao.png')  # Salvar gráfico para o exercício 1(c)

# Exercício 1(f): Método de Euler Aprimorado
y0_f = -1
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

# Gerar a solução numérica com Euler Aprimorado (h=0.1) no primeiro gráfico
t_values, y_values_aprimado_f = euler_aprimorado(eq_f, y0_f, t0, t_end, 0.1)
ax1.plot(t_values, y_values_aprimado_f, label="Solução Numérica: Euler Aprimorado h=0.1")
ax1.set_title("Método de Euler Aprimorado - Exercício 1(f) h=0.1")
ax1.set_xlabel('t')
ax1.set_ylabel('y(t)')
ax1.legend()

# Gerar a solução exata uma vez e plotá-la no segundo gráfico
exact_values_f = sol_f(np.arange(t0, t_end + 0.01, 0.01))  # Solução exata calculada uma vez
ax2.plot(np.arange(t0, t_end + 0.01, 0.01), exact_values_f, label="Solução Exata", linestyle='dashed')  # Plotar solução exata
ax2.set_title("Solução Exata - Exercício 1(f)")
ax2.set_xlabel('t')
ax2.set_ylabel('y(t)')
ax2.legend()

# Salvar a imagem com os dois gráficos lado a lado
save_plot(fig, 'exercicio_1f_h0.1_aprimado_comparacao.png')  # Salvar gráfico para o exercício 1(f)

# Exercício 2(a): Método de Runge-Kutta
t0, t_end, y0_a = 0, 1, 1
h_values = [0.5, 0.25, 0.1]
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))  # Cria dois gráficos lado a lado

# Gerar soluções numéricas para os três valores de h no primeiro gráfico
for h in h_values:
    t_values, y_values_a = runge_kutta(eq_a, y0_a, t0, t_end, h)
    ax1.plot(t_values, y_values_a, label=f'Solução Numérica: h={h}')

# Plotar título, rótulos e legenda para o primeiro gráfico (soluções numéricas)
ax1.set_title("Método de Runge-Kutta - Exercício 2(a) (todas as soluções)")
ax1.set_xlabel('t')
ax1.set_ylabel('y(t)')
ax1.legend()

# Gerar a solução exata uma vez e plotá-la no segundo gráfico
exact_values_a = sol_a(np.arange(t0, t_end + 0.01, 0.01))  # Solução exata calculada uma vez
ax2.plot(np.arange(t0, t_end + 0.01, 0.01), exact_values_a, label="Solução Exata", linestyle='dashed')  # Plotar solução exata
ax2.set_title("Solução Exata - Exercício 2(a)")
ax2.set_xlabel('t')
ax2.set_ylabel('y(t)')
ax2.legend()

# Salvar a imagem com os dois gráficos lado a lado
save_plot(fig, 'exercicio_2a_todas_solucoes_comparacao.png')  # Salvar gráfico para o exercício 2(a)

# Exercício 2(g): Método de Runge-Kutta
y0_g = 0
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))  # Cria dois gráficos lado a lado

# Gerar soluções numéricas para os três valores de h no primeiro gráfico
for h in h_values:
    t_values, y_values_g = runge_kutta(eq_g, y0_g, t0, t_end, h)
    ax1.plot(t_values, y_values_g, label=f'Solução Numérica: h={h}')

# Plotar título, rótulos e legenda para o primeiro gráfico (soluções numéricas)
ax1.set_title("Método de Runge-Kutta - Exercício 2(g) (todas as soluções)")
ax1.set_xlabel('t')
ax1.set_ylabel('y(t)')
ax1.legend()

# Gerar a solução exata uma vez e plotá-la no segundo gráfico
exact_values_g = sol_g(np.arange(t0, t_end + 0.01, 0.01))  # Solução exata calculada uma vez
ax2.plot(np.arange(t0, t_end + 0.01, 0.01), exact_values_g, label="Solução Exata", linestyle='dashed')  # Plotar solução exata
ax2.set_title("Solução Exata - Exercício 2(g)")
ax2.set_xlabel('t')
ax2.set_ylabel('y(t)')
ax2.legend()

# Salvar a imagem com os dois gráficos lado a lado
save_plot(fig, 'exercicio_2g_todas_solucoes_comparacao.png')  # Salvar gráfico para o exercício 2(g)