from blackjack import *
import matplotlib.pyplot as plt

evs = ev_por_contagem(20_000_000, estrategia)

contagens = list(evs.keys())
valores = [ev * 100 for ev in evs.values()]    
cores = ["limegreen" if v > 0 else "red" for v in valores]

plt.style.use("dark_background")
plt.figure(figsize=(11, 6))
plt.bar(contagens, valores, color=cores)
plt.axhline(0, color="white", linewidth=0.8)
plt.xticks(contagens, ["≤ -5", "-4", "-3", "-2", "-1", "0", "+1", "+2", "+3", "+4", "≥ +5"])
plt.xlabel("True count antes da rodada")
plt.ylabel("EV (% da aposta)")
plt.title("Quando a vantagem muda de lado")
plt.savefig("ev_por_contagem.png", dpi=150)
plt.show()