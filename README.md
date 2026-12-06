# WorldForge — gerador procedural de mundos

WorldForge gera um mapa de tiles 2D com oceanos, praias, planícies, florestas, montanhas e neve. Usa uma seed para que a geração seja reproduzível. Exporta uma imagem PNG para visualização e um JSON com os dados do mapa.

## Instalação e execução

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .
worldforge --width 128 --height 128 --seed 42 --out output
```

Devem ser criados `output/world.png` e `output/world.json`. Tente trocar `--seed 42` por `--seed 2026`: o mapa deve mudar. Execute de novo com a mesma seed para obter os mesmos dados.

## Como funciona a geração

### 1. Seed
Uma seed é o valor inicial usado pelo gerador de números pseudoaleatórios. Ela não garante por si só reprodutibilidade se os algoritmos mudarem, mas com o mesmo código, dimensão e seed o resultado deve ser o mesmo.

### 2. Ruído de valor
`noise.py` cria uma pequena grade de valores aleatórios e interpola entre eles para preencher todos os tiles. A função `smoothstep` suaviza a interpolação, formando regiões amplas em vez de pixels aleatórios isolados. É uma alternativa didática ao Perlin noise; não é uma implementação do algoritmo Perlin original.

### 3. Campos de elevação e umidade
`generator.py` gera dois campos de ruído independentes: elevação e umidade. A elevação decide se um tile é oceano, praia, montanha ou neve. A umidade ajuda a separar floresta e planície em terrenos de elevação intermediária.

### 4. Exportação
`exporters.py` converte o nome de cada bioma numa cor e cria um PNG com Pillow. Também exporta JSON com dimensões, seed, legenda, biomas e campos numéricos, que outro programa pode importar.

## Pastas e fluxo

- `noise.py`: campo numérico suave.
- `generator.py`: regras do mapa e classificação de biomas.
- `exporters.py`: JSON e PNG.
- `cli.py`: lê opções do terminal, chama o gerador e mostra estatísticas.

Fluxo: argumentos CLI -> `generate_world` -> `WorldMap` -> exportadores -> arquivos. O gerador não precisa saber onde ou como a imagem será mostrada.

## Testes

```powershell
pip install -e ".[dev]"
pytest
```

## Limitações e melhorias

O ruído de valor é simples e o mapa não garante rios, costas conectadas ou equilíbrio ecológico. Melhorias possíveis: ruído em múltiplas escalas (fractal), rios baseados em descida da elevação, regiões conectadas, estruturas, chunks, exportação para o formato consumido pelo EcoSim ou por um jogo. Guarde `format` e versão no JSON para evoluir o formato sem confundir arquivos antigos.
