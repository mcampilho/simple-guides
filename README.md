# simple-guides

Gerador de guias ilustrados (infográficos em várias páginas), com ou sem analogias, em várias línguas. Cada guia é uma pasta própria. O motor e as ilustrações (comboio, dispositivos, símbolos, biologia, militar, logística, astronomia, segurança, eletricidade) são partilhados por todos os guias.

Cada guia sai em SVG, PNG (4K por omissão) e PDF vetorial.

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
python3 gerar.py --listar                                  # guias disponíveis
python3 gerar.py                                           # todos os guias, todas as línguas
python3 gerar.py --guia redes-sobre-carris --lingua en     # um guia, uma língua
python3 gerar.py --guia redes-sobre-carris --sem-pdf
python3 gerar.py --novo energia-em-casa --titulo "Energia em casa · Guia ilustrado"
python3 gerar.py --guia energia-em-casa --recolher         # lista os textos a traduzir
```

| Opção | O que faz |
|---|---|
| `--guia A B` | Guias a gerar (por omissão, todos) |
| `--lingua pt en` | Línguas (por omissão, as do `guia.json`) |
| `--saida PASTA` | Pasta de saída (por omissão, `saida/`) |
| `--sem-png`, `--sem-pdf` | Não gera PNG ou PDF |
| `--sem-verificar` | Desliga a verificação de transbordo |
| `--recolher` | Atualiza `i18n/_frases.json` do guia com todos os textos em português |
| `--novo NOME` | Cria um guia novo a partir de `modelos/novo-guia` |
| `--listar` | Mostra os guias e as suas línguas |

O resultado fica em `saida/<guia>/<língua>/`: o PDF, a pasta `png/` e a pasta `svg/`. Os extras, como o infográfico isolado, também lá ficam.

No fim de cada guia e língua, o programa avisa de duas coisas:

- **Frases sem tradução.** Essas frases aparecem em português.
- **Possíveis transbordos.** São textos que saem de uma caixa ou ficam encostados à margem. A verificação mede a largura real dos carateres da Inter (`nucleo/larguras_inter.json`). Confirme cada aviso no PNG e, em geral, resolva-o encurtando o texto.

## Estrutura

```
simple-guides/
├─ gerar.py                 programa principal
├─ nucleo/                  motor, igual para todos os guias
│  ├─ paleta.py             cores neutras (GREEN, BLUE, TEAL…)
│  ├─ i18n.py               tradução por camadas
│  ├─ svg.py                texto, quebra de linha, formas, página, formatos, verificação
│  ├─ layout.py             cabeçalho, rodapé, cartões
│  ├─ larguras_inter.json   larguras dos carateres (só para a verificação)
│  └─ i18n/en.json, es.json textos comuns (ex.: "Parte {n} de {total}")
├─ ilustracoes/             desenhos partilhados entre guias
│  ├─ comboio.py            carris, vagões, locomotiva, comboio completo, comboio virado à direita
│  ├─ dispositivos.py       pc, portátil, telemóvel, tablet, tv, raspberry, tomada, impressora, servidor
│  ├─ simbolos.py           casa, wifi, nuvem, aviso, estação
│  ├─ biologia.py           vírus, anticorpo, célula, revestimento das vias respiratórias
│  ├─ militar.py            capacete, estrela, sirene, quartel, fábrica, medalha, mira
│  ├─ logistica.py          contentor, navio, camião, saco a vácuo, máquina de embalar, manifesto
│  ├─ astronomia.py         céu estrelado, Sol, Terra com eixo e noite, Lua, fases, órbitas, raios
│  ├─ eletricidade.py       torre de alta tensão, poste, transformador, subestação, aerogerador, barragem, painéis solares, contador, quadro
│  └─ seguranca.py          cadeado, chave, porta, janela, loja, casa, caixa do correio, selo de lacre, alvará, cartões, pessoa
├─ guias/
│  ├─ redes-sobre-carris/   um guia = uma pasta
│  ├─ corpo-em-guerra/      sistema imunitário contra vírus respiratórios
│  ├─ codecs-e-containers/  codecs de áudio, imagem e vídeo, contentores, arquivos, streaming e texto
│  ├─ terra-e-lua/          rotação, translação, estações, a face escondida da Lua, fases e eclipses
│  ├─ redes-eletricas/      produção, corrente alternada, alta tensão, níveis de tensão, subestações, distribuição e equilíbrio da rede
│  └─ seguranca-informatica/ criptografia, chaves, assinaturas, certificados, hashes, palavras-passe, autenticação, TLS, protocolos e ataques
│     ├─ guia.json          título, línguas, formato, páginas e extras
│     ├─ local.py           cores e desenhos só deste guia
│     ├─ paginas/p0.py …    uma função build(path) por página
│     └─ i18n/              traduções deste guia
├─ modelos/novo-guia/       esqueleto usado por --novo
└─ saida/                   resultados (pode apagar à vontade)
```

As páginas começam sempre assim:

```python
from nucleo import *        # motor e paleta
from ilustracoes import *   # desenhos partilhados
from ..local import *       # o que é só deste guia (tem prioridade)
```

## O ficheiro guia.json

```json
{
  "nome": "Redes sobre carris · Guia ilustrado",
  "linguas": ["pt", "en", "es"],
  "formato": "16:9",
  "png_largura": 3840,
  "paginas": [
    {"modulo": "p0", "titulo": "Capa", "numerada": false},
    {"modulo": "p1", "titulo": "Pontos de partida e de chegada"}
  ],
  "extras": [
    {"modulo": "p5", "titulo": "Infográfico - Redes explicadas com comboios", "argumentos": {"standalone": true}}
  ]
}
```

- **Nomes dos ficheiros.** Os títulos (traduzidos) dão os nomes aos ficheiros de cada página, sem acentos.
- **Total de partes.** O "Parte n de N" conta as páginas com `"numerada"` diferente de `false`.
- **Formatos.** Há três: `16:9` (1920×1080), `A4` (vertical) e `A4-horizontal`. As coordenadas das páginas dependem do formato, por isso escolha-o antes de desenhar. As variáveis `W` e `H` dão a largura e a altura da página.
- **Extras.** São desenhos fora do PDF, gerados pela função `build` de um módulo com os argumentos indicados.

## Criar um guia novo

1. `python3 gerar.py --novo nome-do-guia --titulo "Título · Guia ilustrado"`
2. Edite `guias/nome-do-guia/guia.json` e as páginas em `paginas/`. O modelo traz uma capa e uma página de exemplo.
3. Escreva os textos em português diretamente nas chamadas `text()`, `para()`, `bullets()`, `pill()` e afins.
4. Corra `python3 gerar.py --guia nome-do-guia --recolher` e traduza `i18n/en.json` e `i18n/es.json`. O formato é `"texto em português": "tradução"`.
5. Gere e reveja os avisos.

## Partilhar desenhos entre guias

- Um desenho que só faz sentido num guia fica no `local.py` desse guia.
- Quando outro guia precisar dele, mova-o para `ilustracoes/`. Retire-lhe tudo o que for do tema: rótulos, etiquetas e cores passam a ser parâmetros. O `local.py` de cada guia pode então ter uma pequena função com os valores do tema.
- Exemplo: o comboio partilhado não sabe nada de redes. O guia de redes chama `hero_train` com "Pacote de dados" e a etiqueta "IP de destino".
- Cores: use os nomes neutros da `paleta.py`. No `local.py`, dê-lhes nomes com significado (no guia de redes, `LAN = GREEN` e `ROUTER = TEAL`).
- Para usar setas numa cor nova, chame `add_marker("#rrggbb")` antes de `begin()`.

## Traduções

- A chave é sempre o texto em português.
- A procura vai primeiro a `guias/<guia>/i18n/<língua>.json` e depois a `nucleo/i18n/<língua>.json`.
- Para acrescentar uma língua (por exemplo `fr`): crie `fr.json` no guia e em `nucleo/i18n/` e junte `"fr"` às `linguas` do `guia.json`.
- O guia de redes tem uma tabela-mestra em `i18n/_tabela.py`. `python3 i18n/_gerar_json.py` volta a gerar `en.json` e `es.json` a partir dela. Os outros guias podem editar os JSON diretamente.
