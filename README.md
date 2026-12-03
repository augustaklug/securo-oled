# Preto OLED: temas de preto verdadeiro para o Securo

Plugin de temas do [Securo](https://github.com/securo-finance/securo) para telas OLED e AMOLED. No modo escuro, a página, os cartões e o menu ficam em `#000000`: nessas telas, um pixel preto é um pixel desligado, que não gasta bateria nem emite luz.

São seis temas, iguais em tudo menos na cor de acento.

É um plugin só de temas. Não tem código, não acessa a rede e não lê nenhum dado do workspace.

## Os temas

| Tema | Acento no escuro | Acento no claro |
|---|---|---|
| OLED Mono | `#E8E8E8` | `#222222` |
| OLED Azul | `#7AC3FF` | `#005FA8` |
| OLED Esmeralda | `#68D7A1` | `#007441` |
| OLED Âmbar | `#EEB154` | `#8A4E00` |
| OLED Violeta | `#CBAAFF` | `#6B46A0` |
| OLED Rosa | `#FF99BA` | `#99335A` |

Estes temas existem para o **modo escuro**. No modo claro, cada um define só a cor de acento e deixa o resto com a aparência padrão do Securo, para que o acento não mude quando o sistema alterna entre claro e escuro. Para ficar sempre no preto, escolha "Escuro" nas preferências do Securo, em vez de "Sistema".

A fonte não muda: os temas não definem `font`.

## As regras de desenho

- **Preto verdadeiro nas superfícies grandes.** Fundo da página, cartões, menu lateral e janelas flutuantes usam `#000000`. Um teste falha se alguma delas deixar de ser preta.
- **A borda separa.** Como o cartão tem a cor da página, quem delimita cada bloco é a linha de borda (`#2E2E2E`, 1,6:1 sobre o preto).
- **Texto quase branco.** O texto principal é `#E8E8E8` (17:1), não `#FFFFFF`: branco puro sobre preto puro cria um halo em volta das letras em painéis OLED. O texto secundário é `#A4A4A4` (8,4:1).
- **Cinzas sem matiz.** Texto, borda e preenchimentos são cinzas neutros. A cor fica no acento, nos gráficos e em entradas e saídas.
- **Poucos pixels acesos.** O único preenchimento que acende é o neutro (`#161616`), usado em linhas sob o cursor, etiquetas e trilhos de barra de progresso.
- **Verde e vermelho** aparecem só em entradas e saídas, e diferem também em luminosidade.

### Contraste medido

Igual nos seis temas, sobre o preto:

| Par | Medido | Exigido |
|---|---|---|
| Texto | 17,1:1 | 4,5:1 (Securo e WCAG 1.4.3) |
| Texto secundário | 8,4:1 (7,3:1 sobre o neutro) | 4,5:1 |
| Séries de gráfico, entradas e saídas | no mínimo 6,3:1 | 3:1 (WCAG 1.4.11) |
| Acento no claro, com texto branco | no mínimo 5,9:1 | 4,5:1 |

## Limites conhecidos

- **A economia de bateria depende da tela.** Só painéis OLED e AMOLED desligam o pixel preto. Em LCD o tema é só uma aparência escura, e o preto pode parecer acinzentado.
- **Rastro ao rolar.** Em alguns painéis OLED, pixels que saem do preto total demoram um instante a acender, e textos deixam um leve rastro durante a rolagem. É característica da tela; se incomodar, o tema escuro padrão do Securo ou o [Foco](https://github.com/augustaklug/securo-foco) usam cinza-carvão.
- **Contraste alto.** 17:1 é muito para leitura longa em ambiente claro. Estes temas rendem mais em pouca luz.
- **A borda dos campos de formulário fica em 1,6:1**, abaixo dos 3:1 do WCAG 1.4.11. O Securo usa o mesmo token para a borda dos campos e para todas as divisórias.
- **A cor de erro e o movimento** da interface são do Securo e não mudam com o tema.
- **A barra do navegador e a tela de entrada** não são coloridas pelo tema de um plugin.

## Instalar

Requer Securo 0.24.0 ou mais novo, com `PLUGINS_ENABLED`.

1. Abra o catálogo de plugins do Securo e instale **Preto OLED**.
2. Na biblioteca, aba **Temas**, escolha um dos seis.
3. Nas preferências, escolha o modo **Escuro**.

Para um catálogo próprio, inclua esta pasta ao montar o índice (no deploy privado: `python deploy/build_index.py deploy/plugin-index/site ../securo-oled …`).

## Mudar as cores

`build.py` calcula as cores em OKLCH a partir do matiz de cada acento e escreve o `securo-plugin.json`.

```sh
python build.py           # reescreve securo-plugin.json
python -m pytest          # confere o preto, os contrastes e o modo claro
SECURO_BACKEND=/caminho/securo/backend python -m pytest   # roda também o validador do Securo
```

Mude sempre o `build.py`, nunca o JSON: o primeiro teste falha se os dois divergirem.

O ícone (`icon.png`, 256 px) é um pixel de tela: três subpixels acesos sobre preto.

## Créditos

- O espaço de cor é o [OKLab/OKLCH](https://bottosson.github.io/posts/oklab/), de Björn Ottosson; as matrizes de conversão em `build.py` são as publicadas por ele.
- O contrato de temas, a fórmula de contraste e a lista de tokens são do [Securo](https://github.com/securo-finance/securo).

## Licença

[AGPL-3.0-only](LICENSE), a mesma do Securo.
