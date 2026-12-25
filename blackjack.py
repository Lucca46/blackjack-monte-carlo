import random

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

def ev_edir(mao, carta_aberta, n):
    saldo = 0
    for _ in range (n):
            dealer = jogar_dealer(carta_aberta)
            if meu_total > dealer or dealer > 21:
                saldo += 1
            elif meu_total < dealer:
                saldo -= 1
    return saldo / n
    