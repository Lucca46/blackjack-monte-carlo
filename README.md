# Blackjack Monte Carlo

**English** · [Português](README.pt-BR.md)

A quant case study: expected value, edge, bet sizing and risk of ruin, using blackjack as the laboratory. The simulator is pure Python (standard library only); the charts use `matplotlib` and `numpy`.

## Key results

| Question | Result |
| --- | --- |
| What does basic strategy return? | **−0.68%** of the bet per round (20 million rounds) |
| Does card counting give an edge? | Yes, but only in **about 1 in 4 rounds** |
| What does varying the bet from 1 to 12 units change? | From losing 0.68 to **winning 0.57 units** per 100 rounds |
| Is that edge enough to be safe? | No: **54%** of players starting with 200 units go broke within 10,000 rounds |

<img src="bancas.png" alt="Bankroll paths of 40 card counters starting with 200 units: 16 went broke" width="800">

*40 card counters with the same edge, each starting with 200 units. Red paths went broke (16 of 40). Horizontal axis: rounds. Vertical axis: bankroll in units. The chart labels are in Portuguese.*

## Why blackjack

Blackjack is one of the few casino games where the player's decisions change the odds, so it raises the same questions as a trading strategy:

| Concept | In blackjack | In markets |
| --- | --- | --- |
| **Expected value (EV)** | How much do I make on average by standing or hitting? | What is the expected return of a trade? |
| **Edge** | Does card counting turn the game around? | Is the edge real, or just noise? |
| **Bet sizing** | How much should I bet when the count is favourable? | How large should the position be? |
| **Risk of ruin** | How likely am I to go broke, even with an edge? | How likely is the account to blow up? |

The method is **Monte Carlo**: instead of solving the probabilities by hand, the code plays the same situation thousands or millions of times and measures the outcome.

## Results

### Basic strategy, no counting

*20 million rounds, 6 decks*

| Win | Push | Loss | EV per round |
| :-: | :-: | :-: | :-: |
| 43.25% | 8.83% | 47.91% | **−0.68%** |

The player loses more rounds than they win, yet gives up less than 1% of the bet. Naturals (paid 3:2), doubles and splits make up for most of the difference.

### Card counting

The count is **Hi-Lo**: 2 to 6 add 1, 7 to 9 add 0, and tens and aces subtract 1. Dividing the total by the decks left in the shoe gives the **true count**. The higher it is, the more tens and aces remain, which favours the player.

<img src="ev_por_contagem.png" alt="EV by true count: negative up to 0 and positive from +1" width="800">

*EV (% of the bet) by true count before the round. Chart: 20 million rounds. Table: a separate run of 60 million.*

| True count | ≤ −5 | −4 | −3 | −2 | −1 | 0 | +1 | +2 | +3 | +4 | ≥ +5 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **Rounds** | 4.9% | 3.9% | 6.7% | 12.4% | 18.9% | 26.6% | 11.8% | 6.5% | 3.7% | 2.1% | 2.6% |
| **EV** | −3.76% | −2.17% | −1.81% | −1.26% | −0.92% | −0.42% | **+0.17%** | **+0.49%** | **+0.84%** | **+1.25%** | **+2.05%** |

The edge is there in only 26.7% of the rounds, so the bet has to grow when it appears:

| True count | up to +1 | +2 | +3 | +4 or more |
| --- | :-: | :-: | :-: | :-: |
| **Bet (units)** | 1 | 4 | 8 | 12 |

The playing decisions stay the same. Only the bet size changes, and that turns a loss of 0.68 units per 100 rounds into a gain of 0.57.

### Risk of ruin

*1,000 card counters per scenario, using the bets above. Margin of error: about ±3 percentage points.*

| Starting bankroll | Rounds | Went broke |
| :-: | :-: | :-: |
| 100 units | 10,000 | **77%** |
| 200 units | 10,000 | **54%** |
| 500 units | 10,000 | **13%** |
| 500 units | 50,000 | **38%** |

The strategy is identical in all four rows. What changes is the size of the bankroll relative to the bets, and how long it stays exposed.

### The strategy found by simulation

For each of the **550 starting situations** (55 hands × 10 dealer cards), the code simulated every available play 20,000 times and kept the one with the highest EV.

**Legend:** 🟩 hit · 🟥 stand · 🟦 double · 🟨 split

**Hands without an ace or a pair**

| You \ Dealer | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | A |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **5–8** | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **9** | 🟩 | 🟦 | 🟦 | 🟦 | 🟦 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **10** | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟩 | 🟩 |
| **11** | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟩 | 🟩 |
| **12** | 🟩 | 🟩 | 🟥 | 🟥 | 🟥 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **13–16** | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **17+** | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 |

<details>
<summary><b>Hands with an ace (soft)</b></summary>

| You \ Dealer | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | A |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **A,2** | 🟩 | 🟩 | 🟩 | 🟩 | 🟦 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **A,3** | 🟩 | 🟩 | 🟩 | 🟦 | 🟦 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **A,4** | 🟩 | 🟩 | 🟩 | 🟦 | 🟦 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **A,5** | 🟩 | 🟩 | 🟦 | 🟦 | 🟦 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **A,6** | 🟩 | 🟦 | 🟦 | 🟦 | 🟦 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **A,7** | 🟦 | 🟥 | 🟦 | 🟦 | 🟦 | 🟥 | 🟥 | 🟩 | 🟩 | 🟩 |
| **A,8 / A,9** | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 |

</details>

<details>
<summary><b>Pairs</b></summary>

| You \ Dealer | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | A |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **A,A** | 🟨 | 🟨 | 🟨 | 🟨 | 🟨 | 🟨 | 🟨 | 🟨 | 🟨 | 🟩 |
| **2,2** | 🟩 | 🟩 | 🟨 | 🟨 | 🟨 | 🟨 | 🟩 | 🟩 | 🟩 | 🟩 |
| **3,3** | 🟩 | 🟩 | 🟨 | 🟨 | 🟨 | 🟨 | 🟩 | 🟩 | 🟩 | 🟩 |
| **4,4** | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **5,5** | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟩 | 🟩 |
| **6,6** | 🟩 | 🟩 | 🟨 | 🟨 | 🟨 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **7,7** | 🟨 | 🟨 | 🟨 | 🟨 | 🟨 | 🟨 | 🟩 | 🟩 | 🟩 | 🟩 |
| **8,8** | 🟨 | 🟨 | 🟨 | 🟨 | 🟨 | 🟨 | 🟨 | 🟨 | 🟩 | 🟩 |
| **9,9** | 🟨 | 🟨 | 🟨 | 🟨 | 🟨 | 🟥 | 🟨 | 🟨 | 🟥 | 🟥 |
| **10,10** | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 |

</details>

**Noise in the table.** Compared with an exact calculation under the same assumptions (part of the [reference code](#checking-the-numbers)), **6 of the 550 plays differ**. The largest miss is A,7 against a 3, which should be a double. These are close calls that 20,000 simulations cannot always separate, and together they cost less than 0.01% of the bet per round.

<details>
<summary><b>EV surface in 3D</b></summary>

<img src="ev_3d.png" alt="3D surface of EV by player total and dealer card" width="800">

The height is the EV of the best play in each situation, leaving out splits. There are two peaks: 10 and 11, where doubling pays off, and 19 and 20. The valley between them, from 12 to 16, holds the worst hands in the game. Axes: dealer card (`Carta do dealer`) and player total (`Meu total`).

</details>

<details>
<summary><b>Chance of the dealer busting, by upcard</b></summary>

*200,000 simulations per card, infinite deck*

```
Card    Chance of busting
  2     ██████████████       35.5%
  3     ███████████████      37.3%
  4     ████████████████     39.5%
  5     █████████████████    41.6%
  6     █████████████████    42.3%   ← worst card for the dealer
  7     ██████████           26.2%
  8     ██████████           24.5%
  9     █████████            22.9%
 10     █████████            21.3%
  A     █████                11.6%   ← best card for the dealer
```

</details>

<details>
<summary><b>EV of standing</b></summary>

*100,000 simulations per cell. +1 means always winning, −1 always losing.*

| My total \ Dealer shows | 2 | 6 | 7 | 10 | A |
| :-: | :-: | :-: | :-: | :-: | :-: |
| **12** | −0.292 | −0.155 | −0.475 | −0.581 | −0.769 |
| **16** | −0.296 | −0.156 | −0.476 | −0.578 | −0.770 |
| **17** | −0.154 | +0.011 | −0.108 | −0.467 | −0.637 |
| **20** | +0.640 | +0.704 | +0.772 | +0.435 | +0.146 |

Standing on 12 is worth the same as standing on 16. The dealer never finishes below 17, so any total up to 16 wins only if the dealer busts. The small differences are noise.

</details>

## Checking the numbers

I compared the results with a separate reference simulator, written with AI assistance and not included in this repository. It ran 100 million rounds per scenario:

| Rules | EV per round |
| --- | :-: |
| Reference, with double after split and up to 4 hands | −0.43% |
| Reference, **same table rules as this project** | **−0.62%** |
| **This simulator** | **−0.68%** |

Most of the gap to −0.43% comes from the table rules, not from the code. The remaining 0.06 points are close to the margin of error of 20 million rounds (about ±0.05) and may also reflect the simplifications below.

## Simplifications

- The strategy is computed with an **infinite deck**, then tested on a 6-deck shoe.
- After the first hit, the player follows a **fixed rule** (`limite`) instead of deciding card by card.
- Pairs are split **only once**, with no doubling after a split.
- The dealer stands on every 17, including soft 17, and checks for blackjack before the player acts. The strategy calculation ignores that check, so it is more cautious against a 10 or an ace than published charts.
- The count changes only the **bet size**, never the play.
- The last bet can exceed the remaining bankroll.
- Insurance, surrender and 6:5 tables are not modelled.

## How it works

```mermaid
flowchart LR
    A[Monte Carlo<br/>infinite deck] -->|best play for<br/>550 situations| B[(estrategia.pkl)]
    B --> C[Rounds with a<br/>6-deck shoe]
    C --> D[Win, push, loss<br/>and EV]
    C --> E[Hi-Lo count]
    E --> F[Bet size]
    F --> G[Risk of ruin]
```

The function names are in Portuguese. This table explains each one:

<details>
<summary><b>Function reference</b></summary>

| Function | What it does |
| --- | --- |
| `comprar_carta()` | Draws a card, from ace (1) to 10. |
| `valor_mao(cartas)` | Values a hand. An ace counts as 11 unless that busts the hand. |
| `as_vale_11(mao)` | Tells whether the hand is soft. |
| `jogar_dealer(carta_aberta)` | Plays the dealer's hand up to 17 or more. |
| `chance_estouro(carta_aberta, n)` | Chance of the dealer busting. |
| `ev_parar(meu_total, carta_aberta, n)` | EV of standing. |
| `ev_pedir(mao, carta_aberta, n)` | EV of taking exactly one card. |
| `limite(mao, carta_aberta)` | Total at which to stop hitting: 18 on soft hands, 12 against 2 to 6, 17 against 7 to ace. |
| `ev_continuar(mao, carta_aberta, n)` | EV of hitting until `limite`. |
| `ev_dobrar(mao, carta_aberta, n)` | EV of doubling. |
| `ev_dividir(mao, carta_aberta, n)` | EV of splitting. Split aces get one card each. |
| `melhor_jogada(mao, carta_aberta, n)` | Picks the play with the highest EV. |
| `montar_estrategia(n)` | Builds the table of 550 situations. |
| `criar_sapato(baralhos)` | Builds and shuffles the shoe. |
| `tem_blackjack(mao)` | Tells whether the hand is a natural. |
| `completar_mao(mao, carta_aberta, sapato)` | Draws from the shoe until `limite`. |
| `dealer_joga(mao_dealer, sapato)` | Plays the dealer's hand from the shoe. |
| `resultado(meu_total, dealer)` | +1 for a win, −1 for a loss, 0 for a push. |
| `jogar_rodada(sapato, estrategia)` | Plays a full round. |
| `simular(n, estrategia)` | Rates and EV over `n` rounds, reshuffling below 78 cards. |
| `valor_contagem(carta)` | Hi-Lo value of a card. |
| `true_count(contagem, sapato)` | Running count divided by the decks left. |
| `ev_por_contagem(n, estrategia)` | EV for each true count. |
| `aposta(tc)` | Bet size for a true count. |
| `simular_apostando(n, estrategia)` | Average gain per round with variable bets. |
| `jogar_banca(banca, n, estrategia)` | Plays one bankroll until `n` rounds or ruin. |
| `chance_ruina(banca, n, jogadores, estrategia)` | Share of players who go broke. |

</details>

## How to run

```bash
git clone https://github.com/Lucca46/blackjack-monte-carlo.git
cd blackjack-monte-carlo
python blackjack.py           # 1 million rounds: win, push, loss and EV
```

The simulator needs only Python 3. To explore the other functions, open `python` in the folder:

```python
from blackjack import *
simular(1_000_000, estrategia)              # win, push, loss, EV
ev_por_contagem(5_000_000, estrategia)      # EV for each true count
chance_ruina(200, 10_000, 200, estrategia)  # bankroll, rounds, players
```

To rebuild the charts:

```bash
pip install matplotlib numpy
python graficos.py            # ev_3d.png
python graficos_bancas.py     # bancas.png
python graficos_contagem.py   # ev_por_contagem.png (20 million rounds, the slowest)
```

The strategy is cached in `estrategia.pkl`. If you change the decision logic, delete that file so it is computed again. Results vary slightly between runs because no random seed is set.

## What I learned

- **Win rate is not edge.** The player wins only 43% of the rounds and loses just 0.68% of the bet. What matters is how much each win and each loss pays.
- **An edge does not protect you from going broke.** With the same positive strategy, ruin fell from 77% to 13% just by starting with 500 units instead of 100.
- **Close calls need more data.** With 20,000 simulations, plays with almost equal EV came out in the wrong order. A backtest with few trades has the same problem.
- **Compare like with like.** My EV looked 0.25 points worse than the reference until both used the same table rules, and most of the gap disappeared.

## Next steps

- [ ] Measure the cost of a 6:5 table and of imitating the dealer
- [ ] Decide card by card instead of using the fixed rule
- [ ] Apply the same method (edge, bet sizing, risk of ruin) to B3's Mini Ibovespa futures

---

Built by [@Lucca46](https://github.com/Lucca46)
