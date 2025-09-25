# Projeto de Equações Diferenciais Ordinárias (EDO)

## Objetivo

O projeto visa resolver problemas de equações diferenciais ordinárias utilizando os métodos numéricos de **Euler** e **Runge-Kutta** de 4ª ordem. As soluções aproximadas são comparadas com as soluções exatas, e os resultados são apresentados graficamente.

## Estrutura do Projeto

O código está estruturado da seguinte maneira:

- **`euler.py`**: Implementação do Método de Euler.
- **`runge_kutta.py`**: Implementação do Método de Runge-Kutta.
- **`graficos.py`**: Geração de gráficos comparativos e salvamento dos resultados em CSV.
- **`equacoes.py`**: Definição das equações diferenciais e soluções exatas.
- **`requirements.txt`**: Arquivo com as dependências do projeto.
- **`README.md`**: Documentação do projeto.

## Como Rodar o Projeto

python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
