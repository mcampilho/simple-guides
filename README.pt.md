# simple-guides

[English](README.md) | Português

Gerador de guias ilustrados (infográficos em várias páginas), com ou sem analogias, em várias línguas. Cada guia é uma pasta própria. O motor e as ilustrações (comboio, dispositivos, símbolos, biologia, militar, logística, astronomia, segurança, eletricidade, voo espacial, espaço profundo) são partilhados por todos os guias.

Cada guia sai em SVG, PNG (4K por omissão), PDF vetorial e HTML (uma página de leitura por guia e língua, mais um portal com a lista de todos os guias). Os textos escrevem-se em inglês; os guias são traduzidos para português (Portugal) e espanhol (Espanha).

## Requisitos

- Python 3.8 ou mais recente. Só usa a biblioteca padrão.
- `rsvg-convert` (librsvg), para gerar PNG e PDF:
  - Debian/Ubuntu: `sudo apt install librsvg2-bin`
  - macOS: `brew install librsvg`
  - Windows: MSYS2 (`pacman -S mingw-w64-x86_64-librsvg`) ou WSL
- Fonte **Inter** instalada (https://rsms.me/inter/).

Sem `rsvg-convert`, o programa gera só os SVG.

## Utilização

```bash
python3 generate.py --list                                 # guias disponíveis
python3 generate.py                                        # todos os guias, todas as línguas
python3 generate.py --guide networks-on-rails --lang pt    # um guia, uma língua
python3 generate.py --guide networks-on-rails --no-pdf
python3 generate.py --new energy-at-home --title "Energy at home · Illustrated guide"
python3 generate.py --guide energy-at-home --collect       # lista os textos a traduzir
```

| Opção | O que faz |
|---|---|
| `--guide A B` | Guias a gerar (por omissão, todos) |
| `--lang pt en` | Línguas (por omissão, as do `guide.json`) |
| `--output PASTA` | Pasta de saída (por omissão, `output/`) |
| `--no-png`, `--no-pdf` | Não gera PNG ou PDF |
| `--no-check` | Desliga a verificação de transbordo |
| `--no-html` | Não gera as páginas HTML nem o portal |
| `--collect` | Atualiza `i18n/_phrases.json` do guia com todos os textos na língua base (inglês) |
| `--new NOME` | Cria um guia novo a partir de `templates/new-guide` |
| `--list` | Mostra os guias e as suas línguas |

O resultado fica em `output/<guia>/<língua>/`: o PDF, o `index.html` (o guia para ler no navegador), a pasta `png/` e a pasta `svg/`. Os extras, como o infográfico isolado, também lá ficam.

O portal é `output/index.html` (e `index.pt.html`, `index.es.html`): lista os guias gerados, com a capa e uma ligação para ler cada um. As páginas são autónomas (SVG embutido, sem ficheiros externos), por isso funcionam a partir de uma pasta, de qualquer servidor web ou do GitHub Pages. Teclas do leitor: setas esquerda/direita (ou `k`/`j`) mudam de página e `f` alterna o ajuste ao ecrã.

### Ler online (GitHub Pages)

O .github/workflows/pages.yml gera os guias HTML e o portal a cada push para `master` e publica-os em https://mcampilho.github.io/simple-guides/. Configuração única: Settings > Pages > Source: **GitHub Actions**. A versão online não tem ligações para PDF (PDF/PNG precisam do `rsvg-convert`, que o workflow não instala).

No fim de cada guia e língua, o programa avisa de duas coisas:

- **Frases sem tradução.** Essas frases aparecem em inglês.
- **Possíveis transbordos.** São textos que saem de uma caixa ou ficam encostados à margem. A verificação mede a largura real dos carateres da Inter (`core/inter_widths.json`). Confirme cada aviso no PNG e, em geral, resolva-o encurtando o texto.

## Testes

```bash
python3 -m unittest discover -s tests
```

Verificam as camadas de tradução, que todas as frases de todos os guias estão traduzidas e que nenhuma tabela tem chaves a mais, que as listas de frases estão atualizadas e que cada guia (e o modelo) se gera em todas as línguas sem avisos.

## Estrutura

```
simple-guides/
├─ generate.py              programa principal
├─ core/                    motor, igual para todos os guias
│  ├─ palette.py            cores neutras (GREEN, BLUE, TEAL…)
│  ├─ i18n.py               tradução por camadas e lista central de línguas
│  ├─ svg.py                texto, quebra de linha, formas, página, formatos, verificação
│  ├─ layout.py             cabeçalho, rodapé, cartões
│  ├─ web.py                página de leitura HTML e portal
│  ├─ inter_widths.json     larguras dos carateres (só para a verificação)
│  └─ i18n/pt.json, es.json textos comuns (ex.: "Part {n} of {total}")
├─ illustrations/           desenhos partilhados entre guias
│  ├─ train.py              carris, vagões, locomotiva, comboio completo, comboio virado à direita
│  ├─ devices.py            pc, portátil, telemóvel, tablet, tv, raspberry, tomada, impressora, servidor
│  ├─ symbols.py            casa, wifi, nuvem, aviso, estação
│  ├─ biology.py            vírus, anticorpo, célula, revestimento das vias respiratórias
│  ├─ military.py           capacete, estrela, sirene, quartel, fábrica, medalha, mira
│  ├─ logistics.py          contentor, navio, camião, saco a vácuo, máquina de embalar, manifesto
│  ├─ astronomy.py          céu estrelado, Sol, Terra com eixo e noite, Lua, fases, órbitas, raios
│  ├─ electricity.py        torre de alta tensão, poste, transformador, subestação, aerogerador, barragem, painéis solares, contador, quadro
│  ├─ spaceflight.py        foguetão, propulsor, cápsula, plasma da reentrada, paraquedas, vaivém, estação, astronauta, animais, Voyager
│  ├─ deepspace.py          planetas, estrelas, galáxias, nebulosas, buracos negros, cometas, asteroides, telescópios, sondas, rover
│  └─ security.py           cadeado, chave, porta, janela, loja, casa, caixa do correio, selo de lacre, alvará, cartões, pessoa
├─ guides/
│  ├─ networks-on-rails/    redes de computadores explicadas com comboios, estações e linhas
│  ├─ body-at-war/          sistema imunitário contra vírus respiratórios
│  ├─ codecs-and-containers/ codecs de áudio, imagem e vídeo, contentores, arquivos, streaming e texto
│  ├─ earth-and-moon/       rotação, translação, estações, a face escondida da Lua, fases e eclipses
│  ├─ electricity-grids/    produção, corrente alternada, alta tensão, níveis de tensão, subestações, distribuição e equilíbrio da rede
│  ├─ discovering-the-universe/  planetas, planetas anões, exoplanetas, estrelas, buracos negros, galáxias, telescópios, sondas e módulos em Marte
│  ├─ humans-in-space/      lançamento, vida em órbita, reentrada, Apollo, vaivém e estações, agências espaciais, era privada e acidentes
│  └─ computer-security/    criptografia, chaves, assinaturas, certificados, hashes, palavras-passe, autenticação, TLS, protocolos e ataques
│     ├─ guide.json         título, línguas, formato, páginas e extras
│     ├─ local.py           cores e desenhos só deste guia
│     ├─ pages/p0.py …      uma função build(path) por página
│     └─ i18n/              traduções deste guia
├─ templates/new-guide/     esqueleto usado por --new
├─ tests/                   testes unitários
└─ output/                  resultados (ignorados pelo git; pode apagar à vontade)
```

As páginas começam sempre assim:

```python
from core import *            # motor e paleta
from illustrations import *   # desenhos partilhados
from ..local import *         # o que é só deste guia (tem prioridade)
```

## O ficheiro guide.json

```json
{
  "name": "Networks on Rails · Illustrated guide",
  "description": "Computer networks explained with trains, stations and lines",
  "languages": ["en", "pt", "es"],
  "format": "16:9",
  "png_width": 3840,
  "pages": [
    {"module": "p0", "title": "Cover", "numbered": false},
    {"module": "p1", "title": "Departure and arrival points"}
  ],
  "extras": [
    {"module": "p5", "title": "Infographic - Networks explained with trains", "arguments": {"standalone": true}}
  ]
}
```

- **Nomes dos ficheiros.** Os títulos (traduzidos) dão os nomes aos ficheiros de cada página, sem acentos.
- **Total de partes.** O "Parte n de N" conta as páginas com `"numbered"` diferente de `false`.
- **Formatos.** Há três: `16:9` (1920×1080), `A4` (vertical) e `A4-landscape` (horizontal). As coordenadas das páginas dependem do formato, por isso escolha-o antes de desenhar. As variáveis `W` e `H` dão a largura e a altura da página.
- **Extras.** São desenhos fora do PDF, gerados pela função `build` de um módulo com os argumentos indicados.

## Criar um guia novo

1. `python3 generate.py --new nome-do-guia --title "Title · Illustrated guide"`
2. Edite `guides/nome-do-guia/guide.json` e as páginas em `pages/`. O modelo traz uma capa e uma página de exemplo.
3. Escreva os textos em inglês diretamente nas chamadas `text()`, `para()`, `bullets()`, `pill()` e afins.
4. Corra `python3 generate.py --guide nome-do-guia --collect`, indique as traduções em `i18n/_table.py` e corra `python3 i18n/_generate_json.py` para produzir `pt.json` e `es.json`.
5. Gere, reveja os avisos e corra os testes.

## Partilhar desenhos entre guias

- Um desenho que só faz sentido num guia fica no `local.py` desse guia.
- Quando outro guia precisar dele, mova-o para `illustrations/`. Retire-lhe tudo o que for do tema: rótulos, etiquetas e cores passam a ser parâmetros. O `local.py` de cada guia pode então ter uma pequena função com os valores do tema.
- Exemplo: o comboio partilhado não sabe nada de redes. O guia de redes chama `hero_train` com "Data packet" e a etiqueta "Destination IP".
- Cores: use os nomes neutros da `palette.py`. No `local.py`, dê-lhes nomes com significado (no guia de redes, `LAN = GREEN` e `ROUTER = TEAL`).
- Para usar setas numa cor nova, chame `add_marker("#rrggbb")` antes de `begin()`.

## Traduções

- A língua base é o inglês: a chave é sempre o texto em inglês escrito nas páginas.
- Duas frases inglesas iguais que se traduzem de forma diferente levam um sufixo de contexto, por exemplo `"mild"` e `"mild@@plural"`. O sufixo (tudo a partir de `@@`) nunca aparece.
- A procura vai primeiro a `guides/<guia>/i18n/<língua>.json` e depois a `core/i18n/<língua>.json`. Para o inglês, os ficheiros são ajustes opcionais (um texto vazio esconde uma frase).
- A lista central de línguas é `LANGUAGES` em `core/i18n.py`. Para acrescentar uma (por exemplo `fr`): junte-a aí, crie `fr.json` em cada guia e em `core/i18n/` e junte `"fr"` às `languages` de cada `guide.json`.
- Cada guia tem uma tabela-mestra em `i18n/_table.py` ({inglês: (pt-PT, es-ES)}). `python3 i18n/_generate_json.py` volta a gerar `pt.json` e `es.json` a partir dela e avisa de chaves em falta ou a mais.
