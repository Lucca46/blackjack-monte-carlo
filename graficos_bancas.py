from blackjack import *
import matplotlib.pyplot as plt

def caminho_banca(banca,n, estrategia):
    sapato = criar_sapato(6)
    contagem = 0
    saldo = banca
    historia = [saldo]
    for _ in range(n):
        if len(sapato) < 78:
            sapato = criar_sapato(6)
            contagem = 0
        tc = true_count(contagem, sapato)
        tc = max(-5, min(5, tc))                  
        antes = sapato[:]                         
        ganho = jogar_rodada(sapato, estrategia)
        for carta in antes[len(sapato):]:         
            contagem += valor_contagem(carta)
        saldo += aposta(tc) * ganho
        historia.append(saldo)
        if saldo <= 0:
            return historia
    return historia

plt.style.use("dark_background")
plt.figure(figsize=(12, 7))

quebraram = 0
for _ in range(40):
    caminho = caminho_banca(200, 10_000, estrategia)
    if  caminho[-1] <= 0:                       
        cor = "red"
        quebraram += 1
    else:
        cor = "limegreen"
    plt.plot(caminho, color=cor, alpha=0.6, linewidth=0.8)

plt.axhline(200, color="white", linestyle="--", label="Banca inicial")
plt.xlabel("Rodadas")
plt.ylabel("Banca (unidades)")
plt.title(f"Mesma vantagem, destinos diferentes: {quebraram} de 40 quebraram")
plt.legend()
plt.savefig("bancas.png", dpi=150)
plt.show()