# EXERCÍCIO 1 - Velocidade no Atletismo

Um atleta de corrida participa de uma prova de **100 metros rasos**.
Considerando que ele mantém uma velocidade média constante, o tempo
necessário para percorrer a distância depende da sua velocidade.

A função que representa o **tempo de corrida** $T(v)$, em segundos,
em função da velocidade média $v$, em metros por segundo, é:

$$
T(v) = \frac{100}{v}
$$

Onde:

- $100$ representa a distância da prova, em metros;
- $v$ representa a velocidade média do atleta, em metros por segundo;
- $T(v)$ representa o tempo necessário para completar a prova, em segundos.

## Pede-se:

**a)** Qual será o tempo de um atleta que corre com velocidade média de **10 m/s**?

**b)** Qual deve ser a velocidade média de um atleta para completar os 100 metros em **8 segundos**?

**c)** Forneça o correspondente código Python da solução dos itens a) e b).

**d)** Faça o gráfico da função tempo $T(v)$, considerando velocidades entre **5 m/s e 15 m/s**.

# ✅ RESPOSTA

## ✏️ Resolução analítica

### 1.a) Tempo para velocidade de 10 m/s

Para $v = 10$:

$$
T(10) = \frac{100}{10}
$$

$$
T(10) = 10
$$

**Resposta:** o atleta levará **10 segundos** para completar os 100 metros.

### 1.b) Velocidade necessária para completar a prova em 8 segundos

Temos:

$$
T(v) = 8
$$

Substituindo na função:

$$
\frac{100}{v} = 8
$$

Multiplicando ambos os lados por $v$:

$$
100 = 8v
$$

Portanto:

$$
v = \frac{100}{8}
$$

$$
v = 12,5
$$

**Resposta:** o atleta deve manter uma velocidade média de **12,5 m/s**.

### 1.c) Código Python

O código abaixo calcula o tempo necessário para uma velocidade de 10 m/s
e a velocidade necessária para completar os 100 metros em 8 segundos.

# Função do tempo de corrida
def tempo(v):
    return 100 / v

# Item a
velocidade = 10
tempo_10 = tempo(velocidade)

print("Tempo para percorrer 100 metros:", tempo_10, "segundos")

# Item b
tempo_desejado = 8
velocidade_necessaria = 100 / tempo_desejado

print("Velocidade necessária:", velocidade_necessaria, "m/s")

### Resultado

- Tempo para 100 metros a 10 m/s: **10 segundos**
- Velocidade necessária para completar em 8 segundos: **12,5 m/s**

### 1.d) Gráfico da função tempo

Abaixo será apresentado o gráfico da função:

$$
T(v) = \frac{100}{v}
$$

considerando velocidades entre **5 m/s e 15 m/s**.

### 1.d) Gráfico da função tempo

Abaixo será apresentado o gráfico da função:

$$
T(v) = \frac{100}{v}
$$

considerando velocidades entre **5 m/s e 15 m/s**.

import numpy as np
import matplotlib.pyplot as plt

# Valores de velocidade entre 5 m/s e 15 m/s
v = np.linspace(5, 15, 100)

# Função do tempo
T = 100 / v

# Criando o gráfico
plt.figure(figsize=(8, 5))
plt.plot(v, T, color="blue", linewidth=2)

plt.title("Tempo de corrida em função da velocidade")
plt.xlabel("Velocidade (m/s)")
plt.ylabel("Tempo (segundos)")
plt.grid(True)

plt.show()


