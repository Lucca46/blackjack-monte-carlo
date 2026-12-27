from blackjack import *
import matplotlib.pyplot as plt
import numpy as np


def melhor_ev(mao, carta_aberta, n):
    evs = {
           "suba": ev_continuar(mao, carta_aberta, n),
            "pare": ev_parar(valor_mao(mao), carta_aberta, n),
            "dobre": ev_dobrar(mao, carta_aberta, n),
    }
    return max(evs.values())

maos = [[2, 3], [2, 4], [2, 5], [3, 5], [4, 5], [4, 6], [5, 6], [10, 2],
        [10, 3], [10, 4], [10, 5], [10, 6], [10, 7], [10, 8], [10, 9], [10, 10]]
dealer = [2, 3, 4, 5, 6, 7, 8, 9, 10, 1]

alturas = []
for mao in maos:
    linha = []
    for aberta in dealer:
        linha.append(melhor_ev(mao, aberta, 10_000))        
    alturas.append(linha)          
Z = np.array(alturas)

totais = [valor_mao(mao) for mao in maos]
X, Y = np.meshgrid(range(10), totais)

plt.style.use("dark_background")
fig = plt.figure(figsize=(11, 8))
ax = fig.add_subplot(projection="3d")
sup = ax.plot_surface(X, Y, Z, cmap="RdYlGn", vmin=-0.7, vmax=0.7,
                      edgecolor="black", linewidth=0.3)
ax.set_xticks(range(10), ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Ás"])
ax.set_xlabel("Carta do dealer")
ax.set_ylabel("Meu total")
ax.set_zlabel("EV")
ax.set_title("Onde o jogador ganha e onde perde no Blackjack")
fig.colorbar(sup, shrink=0.6, label="EV por unidade apostada")
ax.view_init(elev=28, azim=-125)
fig.savefig("ev_3d.png", dpi=150)
plt.show()