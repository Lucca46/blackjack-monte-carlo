<div align="center">

# 🃏 Blackjack Monte Carlo

### Um estudo de caso quant: valor esperado, vantagem e risco de ruína, com o blackjack como laboratório.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Método](https://img.shields.io/badge/m%C3%A9todo-Monte%20Carlo-8A2BE2)
![Dependências](https://img.shields.io/badge/depend%C3%AAncias-zero-brightgreen)
![Status](https://img.shields.io/badge/status-em%20desenvolvimento-orange)

</div>

---

## 🎯 A ideia

Blackjack é um dos poucos jogos de cassino em que **as decisões do jogador mudam as probabilidades**. Isso faz dele um laboratório perfeito para os conceitos que movem qualquer estratégia quant:

| Conceito | No blackjack | No mercado |
| --- | --- | --- |
| **Valor esperado (EV)** | Quanto ganho em média ao parar ou ao pedir carta? | Qual o retorno esperado de um trade? |
| **Vantagem (edge)** | A casa ganha sempre, ou a contagem de cartas vira o jogo? | A estratégia tem edge real ou é ruído? |
| **Tamanho da aposta** | Quanto apostar quando a contagem está a favor? | Qual o tamanho certo da posição? |
| **Risco de ruína** | Qual a chance de quebrar a banca mesmo com vantagem? | Qual a chance de zerar a conta? |

O método é **Monte Carlo**: em vez de resolver as probabilidades na mão, o código **joga a mesma situação milhares (ou milhões) de vezes** e mede o resultado.

Tudo em Python puro, só com o módulo `random`.

---

## ❓ As perguntas do estudo de caso

1. Jogando a **estratégia básica**, quantas rodadas eu ganho, empato e perco? Quanto perco em média?
2. Quanto custa jogar mal, por exemplo **imitando o dealer**?
3. Quanto custa sentar numa mesa ruim, que paga o **blackjack 6:5** em vez de 3:2?
4. A **contagem de cartas** dá vantagem? Em quantas rodadas, e de quanto?
5. Mesmo com vantagem, qual o **risco de ruína** da banca?

### 🏁 Metas: os números que o simulador precisa reproduzir

Valores de referência para **6 baralhos**, obtidos com 100 milhões de rodadas por cenário:

| Cenário | Resultado |
| --- | --- |
| ✅ Estratégia básica | Ganha **43,3%** · empata **8,8%** · perde **47,9%** das rodadas. Perde em média **0,43%** da aposta. |
| 🙈 Imitar o dealer | A perda média sobe para **5,7%** |
| 💸 Mesa que paga 6:5 | A perda média sobe para **1,8%** |
| 🧮 Contagem de cartas (apostas de 1 a 12 unidades) | Vantagem em **~27%** das rodadas, com ganho médio de **1,1 unidade a cada 100 rodadas** |
| ☠️ Risco de ruína | **35%** das bancas de 500 unidades quebram em 50 mil rodadas |

> 💡 Ganhar menos rodadas do que perde e ainda assim perder só 0,43%? A diferença vem do blackjack natural (paga 3:2), das dobras e das divisões, que compensam parte das derrotas. E mesmo com vantagem real, 1 em cada 3 bancas quebra. **Edge sem gestão de risco não basta.**

---

## 📊 O que o código já mostra

### 💥 Chance de o dealer estourar, por carta aberta

*200.000 simulações por carta (baralho infinito)*

```
Carta   Chance de estourar
  2     ██████████████       35,5%
  3     ███████████████      37,3%
  4     ████████████████     39,5%
  5     █████████████████    41,6%
  6     █████████████████    42,3%   ← pior carta pro dealer
  7     ██████████           26,2%
  8     ██████████           24,5%
  9     █████████            22,9%
 10     █████████            21,3%
  A     █████                11,6%   ← melhor carta pro dealer
```

Repare no **degrau entre o 6 e o 7**: do 2 ao 6 o dealer quase sempre precisa comprar mais de uma carta, e cada compra é uma nova chance de passar de 21.

### 💰 Valor esperado (EV) de parar

*100.000 simulações por célula. EV de +1 = ganha sempre, −1 = perde sempre.*

| Meu total \ Dealer mostra |   2    |     6      |   7    |   10   |   A    |
| :-----------------------: | :----: | :--------: | :----: | :----: | :----: |
|          **12**           | −0,292 |   −0,155   | −0,475 | −0,581 | −0,769 |
|          **16**           | −0,296 |   −0,156   | −0,476 | −0,578 | −0,770 |
|          **17**           | −0,154 | **+0,011** | −0,108 | −0,467 | −0,637 |
|          **20**           | +0,640 |   +0,704   | +0,772 | +0,435 | +0,146 |

> 🤯 **Parar com 12 ou com 16 dá o mesmo resultado.** O dealer nunca termina abaixo de 17, então qualquer total até 16 só ganha se ele estourar. Os 4 pontos a mais não valem nada.

---

## ⚙️ Como funciona

| Função | O que faz |
| --- | --- |
| `comprar_carta()` | Sorteia uma carta: de Ás (1) a 10, com as figuras (J, Q, K) valendo 10. |
| `valor_mao(cartas)` | Soma a mão. O Ás vale 11 se isso não estourar a mão; senão vale 1. |
| `jogar_dealer(carta_aberta)` | Joga a mão do dealer: compra até chegar a 17 ou mais. |
| `chance_estouro(carta_aberta, n)` | Joga `n` mãos do dealer e conta quantas passaram de 21. |
| `ev_parar(meu_total, carta_aberta, n)` | Compara seu total com o dealer em `n` mãos: +1 vitória, −1 derrota, 0 empate. |
| `ev_edir(mao, carta_aberta, n)` | 🚧 Em construção: o EV de **pedir** carta. |

O dealer segue a regra da casa:

```mermaid
flowchart LR
    A[🂠 Carta aberta] --> B{Total < 17?}
    B -- sim --> C[Compra carta] --> B
    B -- não --> D{Total > 21?}
    D -- sim --> E[💥 Estourou]
    D -- não --> F[✋ Para entre 17 e 21]
```

### Simplificações atuais

- **Baralho infinito:** cada carta é sorteada com reposição. É por isso que os números da seção anterior ainda não são comparáveis às metas de 6 baralhos.
- **O dealer para em qualquer 17**, inclusive o 17 "mole" (com Ás valendo 11).
- **Ainda não entram:** blackjack natural, dobrar, dividir e seguro.

---

## 🚀 Como rodar

Você só precisa de Python 3. Não há nada para instalar.

```bash
git clone https://github.com/Lucca46/blackjack-monte-carlo.git
cd blackjack-monte-carlo
python
```

```python
>>> from blackjack import chance_estouro, ev_parar
>>> chance_estouro(6, 100_000)      # dealer mostrando 6
0.4231
>>> ev_parar(16, 10, 100_000)       # eu com 16, dealer mostrando 10
-0.578
```

> Os valores mudam um pouco a cada execução, porque é uma simulação. Quanto maior o `n`, mais estável o resultado.

---

## 🗺️ Roadmap

**Fase 1: decisões contra o dealer**
- [x] Simular a mão do dealer
- [x] Chance de o dealer estourar por carta aberta
- [x] EV de parar
- [ ] EV de pedir carta
- [ ] Estratégia básica completa: parar, pedir, dobrar e dividir

**Fase 2: a mesa de verdade**
- [ ] Sapato de 6 baralhos, sem reposição
- [ ] Blackjack natural pagando 3:2 × 6:5
- [ ] Taxas de vitória, empate e derrota, e vantagem da casa

**Fase 3: vantagem e risco**
- [ ] Contagem de cartas e apostas de 1 a 12 unidades
- [ ] Risco de ruína: banca de 500 unidades em 50 mil rodadas

**Fase 4: do cassino para o mercado** 📈
- [ ] Aplicar o mesmo método (vantagem, tamanho da aposta, risco de ruína) ao **mini índice da B3**

---

## 📁 Estrutura

```
blackjack-monte-carlo/
├── blackjack.py   # lógica da simulação
└── README.md
```

---

<div align="center">

Feito por [**@Lucca46**](https://github.com/Lucca46) 🎲

</div>
