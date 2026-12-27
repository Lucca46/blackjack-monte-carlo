import random
import os
import pickle


def comprar_carta():
    cartas = [1,2,3,4,5,6,7,8,9,10,10,10,10]
    return random.choice(cartas)

def valor_mao(cartas):
    total = sum(cartas)
    if 1 in cartas and total <= 11:
        total = total + 10    
    return total

def jogar_dealer(carta_aberta):
    mao = [carta_aberta]
    while valor_mao(mao) < 17:
        mao.append(comprar_carta())
    return valor_mao(mao)

def chance_estouro(carta_aberta, n):
    contador = 0
    for _ in range(n):
        mao = jogar_dealer(carta_aberta)
        if mao > 21:
            contador +=1
    return contador / n

def ev_parar(meu_total, carta_aberta, n):
    saldo = 0
    for _ in range (n):
        dealer = jogar_dealer(carta_aberta)
        if meu_total > dealer or dealer > 21:
            saldo += 1
        elif meu_total < dealer:
            saldo -= 1
    return saldo / n

def ev_pedir(mao, carta_aberta, n):
    saldo = 0
    for _ in range (n):
            nova = mao + [comprar_carta()]  
            meu_total = valor_mao(nova)
            if meu_total > 21:
                saldo -= 1
                continue
            dealer = jogar_dealer(carta_aberta)
            if meu_total > dealer or dealer > 21:
                 saldo += 1
            elif meu_total < dealer:
                 saldo -= 1
    return saldo / n

def melhor_jogada(mao, carta_aberta, n):
    evs = {
        "suba": ev_continuar(mao, carta_aberta, n),
        "pare": ev_parar(valor_mao(mao), carta_aberta, n),
        "dobre": ev_dobrar(mao, carta_aberta, n),
    }
    if len(mao) == 2 and mao[0] == mao[1]:
        evs["divida"] = ev_dividir(mao, carta_aberta, n)
    return max(evs, key=evs.get)


def ev_dobrar(mao, carta_aberta, n):
    return ev_pedir(mao, carta_aberta, n) * 2

def limite(mao, carta_aberta):
    if as_vale_11(mao):
        return 18
    if carta_aberta >= 2 and carta_aberta <= 6:
        return 12
    return 17

def ev_continuar(mao, carta_aberta, n):
    saldo = 0
    for _ in range (n):
            nova = mao + [comprar_carta()]
            while valor_mao(nova) < limite(nova, carta_aberta):
                nova.append(comprar_carta())
            meu_total = valor_mao(nova)
            if meu_total > 21:
                saldo -= 1
                continue
            dealer = jogar_dealer(carta_aberta)
            if meu_total > dealer or dealer > 21:
                 saldo += 1
            elif meu_total < dealer:
                 saldo -= 1
    return saldo / n

def as_vale_11(mao):
    return valor_mao(mao) != sum(mao)

def ev_dividir(mao, carta_aberta, n):
    metade = [mao[0]]         
    if metade == [1]:
        return ev_pedir(metade, carta_aberta, n) * 2          
    return ev_continuar(metade, carta_aberta, n) * 2           

def criar_sapato(baralhos):
    um_naipe = [1,2,3,4,5,6,7,8,9,10,10,10,10]
    sapato = um_naipe * 4 * baralhos
    random.shuffle(sapato)
    return sapato

def montar_estrategia(n):
    estrategia = {}
    for a in range(1,11):
        for b in range(a, 11):
            for aberta in range(1, 11):
                estrategia[a,b, aberta] = melhor_jogada([a,b],aberta,n)
    return estrategia

if os.path.exists("estrategia.pkl"):
    with open("estrategia.pkl", "rb") as arquivo:
        estrategia = pickle.load(arquivo)
else:
    estrategia = montar_estrategia(20_000)
    with open("estrategia.pkl", "wb") as arquivo:
        pickle.dump(estrategia, arquivo)

#print(len(estrategia))           
#print(estrategia[(8, 8, 6)])     
#print(estrategia[(3, 10, 6)])    
#print(estrategia[(5, 6, 6)])     

def completar_mao(mao, carta_aberta, sapato):
    nova = mao + [sapato.pop()]
    while valor_mao(nova) < limite(nova, carta_aberta):
        nova.append(sapato.pop())
    return valor_mao(nova)


def dealer_joga(mao_dealer, sapato):
    while valor_mao(mao_dealer) < 17:
        mao_dealer.append(sapato.pop())
    return valor_mao(mao_dealer)

def resultado(meu_total, dealer):
    if meu_total > 21:
        return -1
    elif meu_total > dealer or dealer > 21:
        return +1
    elif dealer > meu_total:
        return -1
    else:
        return +0

def tem_blackjack(mao):
    return 10 in mao and 1 in mao and len(mao) == 2

def jogar_rodada(sapato, estrategia):
    mao = [sapato.pop(), sapato.pop()]
    dealer = [sapato.pop(), sapato.pop()]
    aberta = dealer[0]

    if tem_blackjack(mao) and tem_blackjack(dealer):
        return 0
    if tem_blackjack(mao):
        return +1.5
    if tem_blackjack(dealer):
        return -1
    
    jogada = estrategia[(min(mao), max(mao), aberta)]

    if jogada == "suba":
        meu_total = completar_mao(mao, aberta, sapato)
        return resultado(meu_total, dealer_joga(dealer, sapato))
    if jogada == "pare":
        meu_total = valor_mao(mao)
        return resultado(meu_total, dealer_joga(dealer, sapato))
    if jogada == "dobre":
        meu_total = valor_mao(mao + [sapato.pop()])
        return 2 * resultado(meu_total, dealer_joga(dealer, sapato))
    if jogada == "divida":
        metade = [mao[0]]
        if metade == [1]:
            total_1 = valor_mao(metade + [sapato.pop()])
            total_2 = valor_mao(metade + [sapato.pop()])
        else:
            total_1 = completar_mao(metade, aberta, sapato)
            total_2 = completar_mao(metade, aberta, sapato)
        total_dealer = dealer_joga(dealer, sapato)
        return resultado(total_1, total_dealer) + resultado(total_2, total_dealer)

def simular(n, estrategia):
    sapato = criar_sapato(6)
    vitorias = 0
    empates = 0
    derrotas = 0
    saldo = 0
    for _ in range(n):
        if len(sapato) < 78:
            sapato = criar_sapato(6)
        ganho = jogar_rodada(sapato, estrategia)
        saldo += ganho
        if ganho > 0:
            vitorias += 1
        elif ganho == 0:
            empates += 1
        else:
            derrotas += 1
    return vitorias / n, empates / n, derrotas / n, saldo / n

# Aplicarei o método de contagem Hi-Lo
def valor_contagem(carta):
    if carta >= 2 and carta <= 6:
        return +1
    if carta == 1 or carta == 10:
        return -1
    else:
        return 0

def true_count(contagem,sapato):
    baralhos_restantes = len(sapato) / 52
    return int(contagem // baralhos_restantes)

def ev_por_contagem(n, estrategia):
    sapato = criar_sapato(6)
    contagem = 0
    rodadas = {}
    saldos = {}
    evs = {}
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
        rodadas[tc] = rodadas.get(tc, 0) + 1
        saldos[tc] = saldos.get(tc, 0) + ganho
    for tc in sorted(rodadas):
        evs[tc] = saldos[tc] / rodadas[tc]
        print(f"{tc:>3}  {rodadas[tc] / n:>6.1%}  {saldos[tc] / rodadas[tc]:>7.2%}")
    return evs
#ev_por_contagem(5_000_000, estrategia)

def aposta(tc):
    if tc <= 1:
        return 1
    if tc == 2:
        return 4
    if tc == 3:
        return 8
    return 12

def simular_apostando(n, estrategia):
    sapato = criar_sapato(6)
    contagem = 0
    saldo = 0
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
    return saldo / n

def jogar_banca(banca,n, estrategia):
    sapato = criar_sapato(6)
    contagem = 0
    saldo = banca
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
        if saldo <= 0:
            return 0
    return saldo 

def chance_ruina(banca, n, jogadores, estrategia):
    contador = 0
    for _ in range(jogadores):
        final = jogar_banca(banca, n, estrategia)
        if final == 0:
            contador += 1
    return contador / jogadores

#for banca in [100, 200, 500]:
#print(banca, chance_ruina(banca, 10_000, 200, estrategia))

if __name__ == "__main__":
    v, e, d, ev = simular(1_000_000, estrategia)
    print(f"Vitória {v:.2%}  Empate {e:.2%}  Derrota {d:.2%}  EV {ev:.2%}")
