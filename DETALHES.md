# Preto OLED: detalhes técnicos

Para quem quer conferir as medidas, mudar as cores ou publicar o plugin em um catálogo próprio. Para instalar e usar, veja o [README](README.md).

## As cores de cada tema

| Tema | Acento no escuro | Acento no claro |
|---|---|---|
| OLED Mono | `#E8E8E8` | `#222222` |
| OLED Azul | `#7AC3FF` | `#005FA8` |
| OLED Esmeralda | `#68D7A1` | `#007441` |
| OLED Âmbar | `#EEB154` | `#8A4E00` |
| OLED Violeta | `#CBAAFF` | `#6B46A0` |
| OLED Rosa | `#FF99BA` | `#99335A` |

No modo claro, cada tema define só o acento, o texto sobre ele e a primeira série de gráfico; os outros tokens ficam com os valores padrão do Securo. Assim o acento não muda quando o sistema alterna entre claro e escuro.

Os temas não definem `font`; o raio dos cantos é 0,5 rem.

## As regras de desenho

- **Preto verdadeiro nas superfícies grandes.** Fundo da página, cartões, menu lateral e janelas flutuantes usam `#000000`. Um teste falha se alguma delas deixar de ser preta.
- **A borda separa.** Como o cartão tem a cor da página, quem delimita cada bloco é a linha de borda (`#2E2E2E`, 1,6:1 sobre o preto).
- **Texto quase branco.** O texto principal é `#E8E8E8` (17:1), não `#FFFFFF`: branco puro sobre preto puro cria um halo em volta das letras em painéis OLED. O texto secundário é `#A4A4A4` (8,4:1).
- **Cinzas sem matiz.** Texto, borda e preenchimentos são cinzas neutros. A cor fica no acento, nos gráficos e em entradas e saídas.
- **Poucos pixels acesos.** O único preenchimento que acende é o neutro (`#161616`), usado em linhas sob o cursor, etiquetas e trilhos de barra de progresso.
- **Verde e vermelho** aparecem só em entradas e saídas, e diferem também em luminosidade.

## Contraste medido

Igual nos seis temas, sobre o preto:

| Par | Medido | Exigido |
|---|---|---|
| Texto | 17,1:1 | 4,5:1 (Securo e WCAG 1.4.3) |
| Texto secundário | 8,4:1 (7,3:1 sobre o neutro) | 4,5:1 |
| Séries de gráfico, entradas e saídas | no mínimo 6,3:1 | 3:1 (WCAG 1.4.11) |
| Acento no claro, com texto branco | no mínimo 5,9:1 | 4,5:1 |

## Limites, em termos técnicos

- **Borda dos campos de formulário: 1,6:1**, abaixo dos 3:1 do WCAG 1.4.11. O Securo usa o mesmo token para a borda dos campos e para todas as divisórias.
- **Cor de erro e movimento** são do Securo e não são tokens de tema.
- **Barra do navegador e tela de entrada** não são coloridas pelo tema de um plugin: a barra usa um valor fixo do Securo (`#16171F` no escuro).

## Mudar as cores

`build.py` calcula as cores em OKLCH a partir do matiz de cada acento e escreve o `securo-plugin.json`. As matrizes de conversão são as publicadas por Björn Ottosson.

```sh
python build.py           # reescreve securo-plugin.json
python -m pytest          # confere o preto, os contrastes e o modo claro
SECURO_BACKEND=/caminho/securo/backend python -m pytest   # roda também o validador do Securo
```

Mude sempre o `build.py`, nunca o JSON: o primeiro teste falha se os dois divergirem.

O ícone (`icon.png`, 256 px) é um pixel de tela: três subpixels acesos sobre preto.

## Publicar em um catálogo próprio

Inclua esta pasta ao montar o índice. No deploy privado:

```sh
python deploy/build_index.py deploy/plugin-index/site ../securo-oled …
```
