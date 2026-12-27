# Blackjack Monte Carlo

[English](README.md) · **Português**

Um estudo de caso quant: valor esperado, vantagem, tamanho de aposta e risco de ruína, com o blackjack como laboratório. O simulador é Python puro (só a biblioteca padrão), e os gráficos usam `matplotlib` e `numpy`.

## Principais resultados

| Pergunta | Resultado |
| --- | --- |
| Quanto rende a estratégia básica? | **−0,68%** da aposta por rodada (20 milhões de rodadas) |
| Contar cartas dá vantagem? | Sim, mas só em **cerca de 1 em cada 4 rodadas** |
| O que muda ao variar a aposta de 1 a 12 unidades? | De perder 0,68 para **ganhar 0,57 unidade** a cada 100 rodadas |
| Essa vantagem basta para estar seguro? | Não: **54%** dos jogadores que começam com 200 unidades quebram em até 10 mil rodadas |

<img src="bancas.png" alt="Evolução de 40 bancas de 200 unidades: 16 quebraram" width="800">

*40 jogadores que contam cartas, com a mesma vantagem e 200 unidades cada um. Em vermelho, os que quebraram (16 de 40).*

## Por que blackjack

Blackjack é um dos poucos jogos de cassino em que as decisões do jogador mudam as probabilidades. Por isso ele levanta as mesmas perguntas que uma estratégia de mercado:

| Conceito | No blackjack | No mercado |
| --- | --- | --- |
| **Valor esperado (EV)** | Quanto ganho em média ao parar ou ao pedir carta? | Qual o retorno esperado de um trade? |
| **Vantagem (edge)** | A contagem de cartas vira o jogo? | A vantagem é real ou é ruído? |
| **Tamanho da aposta** | Quanto apostar quando a contagem está a favor? | Qual o tamanho certo da posição? |
| **Risco de ruína** | Qual a chance de quebrar mesmo com vantagem? | Qual a chance de zerar a conta? |

O método é **Monte Carlo**: em vez de resolver as probabilidades na mão, o código joga a mesma situação milhares ou milhões de vezes e mede o resultado.

## Resultados

### Estratégia básica, sem contagem

*20 milhões de rodadas, 6 baralhos*

| Vitória | Empate | Derrota | EV por rodada |
| :-: | :-: | :-: | :-: |
| 43,25% | 8,83% | 47,91% | **−0,68%** |

O jogador perde mais rodadas do que ganha e, mesmo assim, deixa menos de 1% da aposta na mesa. O blackjack natural (paga 3:2), as dobras e as divisões compensam a maior parte da diferença.

### Contagem de cartas

O método é o **Hi-Lo**: cartas de 2 a 6 somam 1, de 7 a 9 não mudam nada, e 10 e Ás subtraem 1. Dividindo a soma pelos baralhos que restam no sapato, sai o **true count**. Quanto maior ele é, mais 10 e Ases restam, e isso favorece o jogador.

<img src="ev_por_contagem.png" alt="EV por true count: negativo até 0 e positivo a partir de +1" width="800">

*Gráfico: 20 milhões de rodadas. Tabela: outra simulação, de 60 milhões.*

| True count | ≤ −5 | −4 | −3 | −2 | −1 | 0 | +1 | +2 | +3 | +4 | ≥ +5 |
| --- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| **Rodadas** | 4,9% | 3,9% | 6,7% | 12,4% | 18,9% | 26,6% | 11,8% | 6,5% | 3,7% | 2,1% | 2,6% |
| **EV** | −3,76% | −2,17% | −1,81% | −1,26% | −0,92% | −0,42% | **+0,17%** | **+0,49%** | **+0,84%** | **+1,25%** | **+2,05%** |

A vantagem só existe em 26,7% das rodadas, então a aposta precisa crescer quando ela aparece:

| True count | até +1 | +2 | +3 | +4 ou mais |
| --- | :-: | :-: | :-: | :-: |
| **Aposta (unidades)** | 1 | 4 | 8 | 12 |

As jogadas continuam as mesmas. Só o tamanho da aposta muda, e isso transforma uma perda de 0,68 unidade a cada 100 rodadas em um ganho de 0,57.

### Risco de ruína

*1.000 jogadores que contam cartas por cenário, com as apostas acima. Margem de erro: cerca de ±3 pontos percentuais.*

| Banca inicial | Rodadas | Quebraram |
| :-: | :-: | :-: |
| 100 unidades | 10 mil | **77%** |
| 200 unidades | 10 mil | **54%** |
| 500 unidades | 10 mil | **13%** |
| 500 unidades | 50 mil | **38%** |

A estratégia é a mesma nas quatro linhas. O que muda é o tamanho da banca em relação às apostas e por quanto tempo ela fica exposta.

### A estratégia encontrada pela simulação

Para cada uma das **550 situações iniciais** (55 mãos × 10 cartas do dealer), o código simulou 20 mil vezes cada jogada possível e ficou com a de maior EV.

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

**Ruído na tabela.** Em comparação com um cálculo exato feito com as mesmas premissas (parte do [código de referência](#conferindo-os-números)), **6 das 550 jogadas são diferentes**. O maior erro é A,7 contra 3, que deveria ser dobre. São decisões apertadas, que 20 mil simulações nem sempre conseguem separar, e juntas custam menos de 0,01% da aposta por rodada.

<details>
<summary><b>Superfície 3D do EV</b></summary>

<img src="ev_3d.png" alt="Superfície 3D do EV por total do jogador e carta do dealer" width="800">

A altura é o EV da melhor jogada em cada situação, sem contar divisões. São dois picos: 10 e 11, onde vale dobrar, e 19 e 20. O vale entre eles, do 12 ao 16, reúne as piores mãos do jogo.

</details>

<details>
<summary><b>Chance de o dealer estourar, por carta aberta</b></summary>

*200 mil simulações por carta, baralho infinito*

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

</details>

<details>
<summary><b>EV de parar</b></summary>

*100 mil simulações por célula. +1 significa ganhar sempre, e −1, perder sempre.*

| Meu total \ Dealer mostra | 2 | 6 | 7 | 10 | A |
| :-: | :-: | :-: | :-: | :-: | :-: |
| **12** | −0,292 | −0,155 | −0,475 | −0,581 | −0,769 |
| **16** | −0,296 | −0,156 | −0,476 | −0,578 | −0,770 |
| **17** | −0,154 | +0,011 | −0,108 | −0,467 | −0,637 |
| **20** | +0,640 | +0,704 | +0,772 | +0,435 | +0,146 |

Parar com 12 vale o mesmo que parar com 16. O dealer nunca termina abaixo de 17, então qualquer total até 16 só ganha se ele estourar. As pequenas diferenças são ruído.

</details>

## Conferindo os números

Comparei os resultados com um simulador de referência separado, escrito com ajuda de IA e que não está neste repositório. Ele jogou 100 milhões de rodadas por cenário:

| Regras | EV por rodada |
| --- | :-: |
| Referência, podendo dobrar após dividir e ter até 4 mãos | −0,43% |
| Referência, **com as mesmas regras de mesa deste projeto** | **−0,62%** |
| **Este simulador** | **−0,68%** |

A maior parte da diferença para −0,43% vem das regras da mesa, não do código. O 0,06 ponto que sobra fica perto da margem de erro de 20 milhões de rodadas (cerca de ±0,05) e também pode refletir as simplificações abaixo.

## Simplificações

- A estratégia é calculada com **baralho infinito** e depois testada em um sapato de 6 baralhos.
- Depois da primeira carta pedida, o jogador segue uma **regra fixa** (`limite`) em vez de decidir carta a carta.
- O par é dividido **uma vez só**, sem dobrar depois.
- O dealer para em qualquer 17, inclusive o 17 com Ás valendo 11, e confere blackjack antes de o jogador agir. O cálculo da estratégia ignora essa conferência e, por isso, é mais cauteloso contra 10 e Ás do que as tabelas publicadas.
- A contagem só muda o **tamanho da aposta**, nunca a jogada.
- A última aposta pode passar do saldo da banca.
- Seguro, rendição e mesas 6:5 não entram.

## Como funciona

```mermaid
flowchart LR
    A[Monte Carlo<br/>baralho infinito] -->|melhor jogada para<br/>550 situações| B[(estrategia.pkl)]
    B --> C[Rodadas com sapato<br/>de 6 baralhos]
    C --> D[Vitória, empate,<br/>derrota e EV]
    C --> E[Contagem Hi-Lo]
    E --> F[Tamanho da aposta]
    F --> G[Risco de ruína]
```

<details>
<summary><b>O que cada função faz</b></summary>

| Função | O que faz |
| --- | --- |
| `comprar_carta()` | Sorteia uma carta, de Ás (1) a 10. |
| `valor_mao(cartas)` | Soma a mão. O Ás vale 11, a não ser que isso estoure a mão. |
| `as_vale_11(mao)` | Diz se a mão tem um Ás valendo 11. |
| `jogar_dealer(carta_aberta)` | Joga a mão do dealer até 17 ou mais. |
| `chance_estouro(carta_aberta, n)` | Chance de o dealer estourar. |
| `ev_parar(meu_total, carta_aberta, n)` | EV de parar. |
| `ev_pedir(mao, carta_aberta, n)` | EV de pedir exatamente uma carta. |
| `limite(mao, carta_aberta)` | Total em que se para de pedir: 18 com Ás valendo 11, 12 contra 2 a 6, 17 contra 7 a Ás. |
| `ev_continuar(mao, carta_aberta, n)` | EV de pedir até atingir o `limite`. |
| `ev_dobrar(mao, carta_aberta, n)` | EV de dobrar. |
| `ev_dividir(mao, carta_aberta, n)` | EV de dividir. Ases divididos recebem uma carta cada. |
| `melhor_jogada(mao, carta_aberta, n)` | Escolhe a jogada de maior EV. |
| `montar_estrategia(n)` | Monta a tabela das 550 situações. |
| `criar_sapato(baralhos)` | Monta e embaralha o sapato. |
| `tem_blackjack(mao)` | Diz se a mão é um blackjack natural. |
| `completar_mao(mao, carta_aberta, sapato)` | Pede cartas do sapato até o `limite`. |
| `dealer_joga(mao_dealer, sapato)` | Joga a mão do dealer com cartas do sapato. |
| `resultado(meu_total, dealer)` | +1 vitória, −1 derrota, 0 empate. |
| `jogar_rodada(sapato, estrategia)` | Joga uma rodada completa. |
| `simular(n, estrategia)` | Taxas e EV em `n` rodadas. Reembaralha com menos de 78 cartas. |
| `valor_contagem(carta)` | Valor da carta no Hi-Lo. |
| `true_count(contagem, sapato)` | Contagem dividida pelos baralhos que restam. |
| `ev_por_contagem(n, estrategia)` | EV de cada true count. |
| `aposta(tc)` | Tamanho da aposta para um true count. |
| `simular_apostando(n, estrategia)` | Ganho médio por rodada com aposta variável. |
| `jogar_banca(banca, n, estrategia)` | Joga uma banca por até `n` rodadas ou até quebrar. |
| `chance_ruina(banca, n, jogadores, estrategia)` | Fração dos jogadores que quebram. |

</details>

## Como rodar

```bash
git clone https://github.com/Lucca46/blackjack-monte-carlo.git
cd blackjack-monte-carlo
python blackjack.py           # 1 milhão de rodadas: vitória, empate, derrota e EV
```

O simulador só precisa do Python 3. Para explorar as outras funções, abra o `python` na pasta:

```python
from blackjack import *
simular(1_000_000, estrategia)              # vitória, empate, derrota, EV
ev_por_contagem(5_000_000, estrategia)      # EV de cada true count
chance_ruina(200, 10_000, 200, estrategia)  # banca, rodadas, jogadores
```

Para gerar os gráficos de novo:

```bash
pip install matplotlib numpy
python graficos.py            # ev_3d.png
python graficos_bancas.py     # bancas.png
python graficos_contagem.py   # ev_por_contagem.png (20 milhões de rodadas, o mais demorado)
```

A estratégia fica salva em `estrategia.pkl`. Se você mudar a lógica de decisão, apague esse arquivo para que ela seja recalculada. Os resultados variam um pouco a cada execução, porque o código não fixa a semente aleatória.

## O que aprendi

- **Taxa de acerto não é vantagem.** O jogador ganha só 43% das rodadas e perde apenas 0,68% da aposta. O que importa é quanto cada vitória e cada derrota pagam.
- **Ter vantagem não impede de quebrar.** Com a mesma estratégia positiva, a ruína caiu de 77% para 13% só por começar com 500 unidades em vez de 100.
- **Decisões apertadas pedem mais dados.** Com 20 mil simulações, jogadas de EV quase igual saíram na ordem errada. Um backtest com poucos trades tem o mesmo problema.
- **Só dá para comparar o que é comparável.** Meu EV parecia 0,25 ponto pior que a referência até os dois usarem as mesmas regras de mesa, e a maior parte da diferença sumiu.

## Próximos passos

- [ ] Medir o custo de uma mesa 6:5 e de imitar o dealer
- [ ] Decidir carta a carta em vez de usar a regra fixa
- [ ] Aplicar o mesmo método (vantagem, tamanho de aposta, risco de ruína) ao mini índice da B3

---

Feito por [@Lucca46](https://github.com/Lucca46)
