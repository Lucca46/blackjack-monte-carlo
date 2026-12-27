<div align="center">

# 🃏 Blackjack Monte Carlo

### Um estudo de caso quant: valor esperado, vantagem e risco de ruína, com o blackjack como laboratório.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Método](https://img.shields.io/badge/m%C3%A9todo-Monte%20Carlo-8A2BE2)
![Gráficos](https://img.shields.io/badge/gr%C3%A1ficos-matplotlib-11557C)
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

A simulação é Python puro, só com a biblioteca padrão. Os gráficos usam `matplotlib` e `numpy`.

---

## ❓ As perguntas do estudo de caso

1. Jogando a **estratégia básica**, quantas rodadas eu ganho, empato e perco? Quanto perco em média?
2. Quanto custa jogar mal, por exemplo **imitando o dealer**?
3. Quanto custa sentar numa mesa ruim, que paga o **blackjack 6:5** em vez de 3:2?
4. A **contagem de cartas** dá vantagem? Em quantas rodadas, e de quanto?
5. Mesmo com vantagem, qual o **risco de ruína** da banca?

### 🏁 Placar: metas × simulador

As metas são valores de referência para **6 baralhos**, obtidos com 100 milhões de rodadas por cenário. A última coluna é o que este código mede hoje.

| Cenário | Meta | Este simulador |
| --- | --- | --- |
| ✅ Estratégia básica: taxas | Ganha **43,3%** · empata **8,8%** · perde **47,9%** | **43,25%** · **8,83%** · **47,91%** |
| 💰 Estratégia básica: perda média | **0,43%** da aposta | **0,68%** |
| 🧮 Contagem: rodadas com vantagem | **~27%** | **26,7%** |
| 🧮 Contagem: ganho apostando de 1 a 12 unidades | **1,1 unidade** a cada 100 rodadas | **0,57 unidade** |
| ☠️ Ruína: banca de 500 unidades, 50 mil rodadas | **35%** quebram | **38%** quebram |
| 🙈 Imitar o dealer | A perda média sobe para **5,7%** | ainda não medido |
| 💸 Mesa que paga 6:5 | A perda média sobe para **1,8%** | ainda não medido |

> 💡 Ganhar menos rodadas do que perde e ainda assim perder só 0,43%? A diferença vem do blackjack natural (paga 3:2), das dobras e das divisões, que compensam parte das derrotas. E mesmo com vantagem real, mais de 1 em cada 3 bancas quebra. **Edge sem gestão de risco não basta.**

---

## 📊 O que o simulador já mostra

### 🃏 A contagem de cartas vira o jogo

O método é o **Hi-Lo**: cartas de 2 a 6 somam +1, de 7 a 9 não mudam nada, e 10 e Ás somam −1. Dividindo a soma pelos baralhos que restam, sai o **true count**. Quanto maior, mais 10 e Ases sobram no sapato, e isso favorece o jogador.

<div align="center">
<img src="ev_por_contagem.png" alt="EV por true count: negativo até 0 e positivo a partir de +1" width="800">
</div>

*O gráfico usa uma amostra menor que a tabela abaixo, por isso a barra do +4 aparece acima da do +5. É ruído: com 60 milhões de rodadas, a vantagem cresce a cada passo da contagem.*

*60 milhões de rodadas*

| True count | ≤ −5 | −4 | −3 | −2 | −1 | 0 | +1 | +2 | +3 | +4 | ≥ +5 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **Rodadas** | 4,9% | 3,9% | 6,7% | 12,4% | 18,9% | 26,6% | 11,8% | 6,5% | 3,7% | 2,1% | 2,6% |
| **EV** | −3,76% | −2,17% | −1,81% | −1,26% | −0,92% | −0,42% | **+0,17%** | **+0,49%** | **+0,84%** | **+1,25%** | **+2,05%** |

A vantagem existe, mas só em **1 a cada 4 rodadas**. Por isso o tamanho da aposta importa tanto:

| True count | até +1 | +2 | +3 | +4 ou mais |
| --- | :-: | :-: | :-: | :-: |
| **Aposta (unidades)** | 1 | 4 | 8 | 12 |

> 🔄 **Mesmo jogo, mesmas decisões, resultado oposto.** Apostando sempre 1 unidade, o jogador **perde 0,68** a cada 100 rodadas. Variando a aposta com a contagem, ele **ganha 0,57**.

### ☠️ Ter vantagem não impede de quebrar

Cada linha é um jogador que começa com 200 unidades, conta cartas e joga até 10 mil rodadas. Em vermelho, os que quebraram:

<div align="center">
<img src="bancas.png" alt="Evolução de 40 bancas de 200 unidades: 16 quebraram" width="800">
</div>

*1.000 jogadores por cenário*

| Banca inicial | Rodadas | Quebraram |
| :-: | :-: | :-: |
| 100 unidades | 10 mil | **77%** |
| 200 unidades | 10 mil | **54%** |
| 500 unidades | 10 mil | **13%** |
| 500 unidades | 50 mil | **38%** |

> 📉 **A estratégia é a mesma nas quatro linhas.** O que muda é o tamanho da banca em relação à aposta e por quanto tempo ela fica exposta. É a mesma lógica do tamanho de posição no mercado.

### 🎰 Rodada completa, sem contagem

*20 milhões de rodadas, 6 baralhos*

| 🏆 Vitória | 🤝 Empate | ❌ Derrota | 💰 EV por rodada |
| :-: | :-: | :-: | :-: |
| **43,25%** | **8,83%** | **47,91%** | **−0,68%** |

> 🎯 **As taxas já batem com a meta.** O EV ainda está 0,25 ponto percentual pior. A diferença provavelmente vem das [simplificações atuais](#simplificações-atuais), como a regra fixa usada depois da primeira carta pedida.

### 🏔️ O relevo do blackjack

<div align="center">
<img src="ev_3d.png" alt="Superfície 3D do EV por total do jogador e carta do dealer" width="800">
</div>

A altura é o EV da melhor jogada em cada situação (sem contar divisões). São duas montanhas: uma no **10 e 11**, onde vale dobrar, e outra no **19 e 20**. Entre elas fica o vale do **12 ao 16**, as piores mãos do jogo.

### 🧠 A estratégia que a simulação descobriu

Ninguém programou a tabela abaixo: para cada uma das **550 situações iniciais** (55 mãos × 10 cartas do dealer), o código simulou 20 mil vezes cada jogada possível e ficou com a de maior EV.

**Legenda:** 🟩 suba (pedir carta) · 🟥 pare · 🟦 dobre · 🟨 divida

**Mãos sem Ás e sem par**

| Você \ Dealer | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | A |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **5–8** | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **9** | 🟩 | 🟦 | 🟦 | 🟦 | 🟦 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **10** | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟩 | 🟩 |
| **11** | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟦 | 🟩 | 🟩 |
| **12** | 🟩 | 🟩 | 🟥 | 🟥 | 🟥 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **13–16** | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟩 | 🟩 | 🟩 | 🟩 | 🟩 |
| **17+** | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 | 🟥 |

<details>
<summary><b>Mãos com Ás (soft)</b></summary>

| Você \ Dealer | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | A |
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
<summary><b>Pares</b></summary>

| Você \ Dealer | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | A |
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

> 🔍 **Ruído também é dado.** Em 2 casos, mãos com o mesmo total receberam jogadas diferentes (11 contra 10 e 12 contra 4). Quando duas opções têm EV quase igual, 20 mil simulações não bastam para separá-las. É o mesmo problema de distinguir edge de sorte no mercado.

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

O simulador trabalha em três etapas:

```mermaid
flowchart LR
    A[🧪 Monte Carlo<br/>baralho infinito] -->|melhor jogada para<br/>550 situações| B[(estrategia.pkl)]
    B --> C[🎰 Rodadas com<br/>sapato de 6 baralhos]
    C --> D[📊 Vitória · Empate<br/>Derrota · EV]
    C --> E[🧮 Contagem Hi-Lo]
    E --> F[💵 Tamanho<br/>da aposta]
    F --> G[☠️ Risco de ruína]
```

**1. Descobrir a estratégia (baralho infinito)**

| Função | O que faz |
| --- | --- |
| `comprar_carta()` | Sorteia uma carta: de Ás (1) a 10, com as figuras (J, Q, K) valendo 10. |
| `valor_mao(cartas)` | Soma a mão. O Ás vale 11 se isso não estourar a mão; senão vale 1. |
| `as_vale_11(mao)` | Diz se a mão é "mole", ou seja, se tem um Ás valendo 11. |
| `jogar_dealer(carta_aberta)` | Joga a mão do dealer: compra até chegar a 17 ou mais. |
| `chance_estouro(carta_aberta, n)` | Joga `n` mãos do dealer e conta quantas passaram de 21. |
| `ev_parar(meu_total, carta_aberta, n)` | EV de parar com o total atual. |
| `ev_pedir(mao, carta_aberta, n)` | EV de pedir **exatamente uma** carta e parar. |
| `limite(mao, carta_aberta)` | Até onde continuar pedindo: 18 com Ás valendo 11, 12 contra 2 a 6, e 17 contra 7 a A. |
| `ev_continuar(mao, carta_aberta, n)` | EV de pedir carta e seguir pedindo até atingir o `limite`. |
| `ev_dobrar(mao, carta_aberta, n)` | EV de dobrar: aposta em dobro e recebe uma única carta. |
| `ev_dividir(mao, carta_aberta, n)` | EV de dividir o par e jogar cada metade. Ases recebem só uma carta cada. |
| `melhor_jogada(mao, carta_aberta, n)` | Compara suba, pare, dobre (e divida, se for par) e fica com o maior EV. |
| `montar_estrategia(n)` | Calcula a melhor jogada para as 550 situações iniciais. |

**2. Jogar de verdade (sapato de 6 baralhos)**

| Função | O que faz |
| --- | --- |
| `criar_sapato(baralhos)` | Monta e embaralha o sapato. |
| `tem_blackjack(mao)` | Diz se a mão é um blackjack natural (Ás + 10). |
| `completar_mao(mao, carta_aberta, sapato)` | Pede cartas do sapato até o `limite`. |
| `dealer_joga(mao_dealer, sapato)` | O dealer compra do sapato até 17 ou mais. |
| `resultado(meu_total, dealer)` | +1 vitória, −1 derrota, 0 empate. |
| `jogar_rodada(sapato, estrategia)` | Distribui as cartas, confere blackjack (paga 3:2) e aplica a estratégia. |
| `simular(n, estrategia)` | Joga `n` rodadas e devolve as taxas e o EV. Reembaralha quando restam menos de 78 cartas. |

**3. Contar, apostar e sobreviver**

| Função | O que faz |
| --- | --- |
| `valor_contagem(carta)` | Valor da carta no Hi-Lo: +1, 0 ou −1. |
| `true_count(contagem, sapato)` | Divide a contagem pelos baralhos que restam no sapato. |
| `ev_por_contagem(n, estrategia)` | Mede a frequência e o EV de cada true count, de −5 a +5. |
| `aposta(tc)` | Define a aposta: 1, 4, 8 ou 12 unidades. |
| `simular_apostando(n, estrategia)` | Ganho médio por rodada variando a aposta com a contagem. |
| `jogar_banca(banca, n, estrategia)` | Joga até `n` rodadas com uma banca e para se ela zerar. |
| `chance_ruina(banca, n, jogadores, estrategia)` | Fração dos jogadores que quebram. |

### Simplificações atuais

- **A estratégia é calculada com baralho infinito** e depois testada no sapato de 6 baralhos.
- **Depois da primeira carta pedida, o jogador segue uma regra fixa** (`limite`) em vez de decidir carta a carta.
- **A divisão é simples:** uma vez só, sem dobrar depois de dividir.
- **O dealer para em qualquer 17**, inclusive o 17 "mole", e confere blackjack antes de você jogar.
- **A contagem só muda o tamanho da aposta**, não a jogada escolhida.
- **A última aposta pode passar do saldo:** o jogador não reduz a aposta quando a banca está no fim.
- **Ainda não entram:** seguro, rendição (surrender) e a mesa 6:5.

---

## 🚀 Como rodar

```bash
git clone https://github.com/Lucca46/blackjack-monte-carlo.git
cd blackjack-monte-carlo
```

**Simulação** (só Python 3, nada para instalar). Abra o `python` nessa pasta:

```python
>>> from blackjack import *
>>> simular(1_000_000, estrategia)                    # vitória, empate, derrota, EV
>>> ev_por_contagem(5_000_000, estrategia)            # EV de cada true count
>>> chance_ruina(200, 10_000, 200, estrategia)        # banca, rodadas, jogadores
```

**Gráficos:**

```bash
pip install matplotlib numpy
python graficos.py            # ev_3d.png
python graficos_bancas.py     # bancas.png
python graficos_contagem.py   # ev_por_contagem.png (20 milhões de rodadas, é o mais demorado)
```

> A estratégia fica salva em `estrategia.pkl`. Se você mudar a lógica de decisão, **apague esse arquivo** para que ela seja recalculada; a primeira execução sem ele demora mais.
>
> Os valores mudam um pouco a cada execução, porque é uma simulação.

---

## 🗺️ Roadmap

**Fase 1: decisões contra o dealer**
- [x] Simular a mão do dealer
- [x] Chance de o dealer estourar por carta aberta
- [x] EV de parar e de pedir carta
- [x] Estratégia básica completa: parar, pedir, dobrar e dividir
- [ ] Fechar a diferença de EV para a meta (−0,43%)

**Fase 2: a mesa de verdade**
- [x] Sapato de 6 baralhos, sem reposição
- [x] Blackjack natural pagando 3:2
- [x] Taxas de vitória, empate e derrota, e vantagem da casa
- [ ] Comparar com a mesa que paga 6:5
- [ ] Medir o custo de imitar o dealer

**Fase 3: vantagem e risco**
- [x] Contagem de cartas (Hi-Lo) e EV por true count
- [x] Apostas de 1 a 12 unidades conforme a contagem
- [x] Risco de ruína por tamanho de banca
- [x] Gráficos: EV em 3D, EV por contagem e evolução das bancas

**Fase 4: do cassino para o mercado** 📈
- [ ] Aplicar o mesmo método (vantagem, tamanho da aposta, risco de ruína) ao **mini índice da B3**

---

## 📁 Estrutura

```
blackjack-monte-carlo/
├── blackjack.py            # lógica da simulação
├── estrategia.pkl          # estratégia já calculada (cache)
├── graficos.py             # gera ev_3d.png
├── graficos_bancas.py      # gera bancas.png
├── graficos_contagem.py    # gera ev_por_contagem.png
└── README.md
```

---

<div align="center">

Feito por [**@Lucca46**](https://github.com/Lucca46) 🎲

</div>
