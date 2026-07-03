# Radar de Leiloes

Base extraida do mapa "Leiloes do Brasil" em 03/07/2026.

## Arquivos

- `radar_leiloes_eventos_futuros.csv`: eventos da camada de atualizacao, com data, UF, local e link.
- `radar_leiloes_patios.csv`: patios fixos de leiloeiros.
- `radar_leiloes_base_completa.csv`: todos os registros do mapa.
- `radar_leiloes.py`: buscador simples para consultar a base.

## Exemplos

Buscar eventos com maquinas em Minas Gerais:

```bash
python3 radar_leiloes.py maquinas --uf MG
```

Buscar caminhoes em GO:

```bash
python3 radar_leiloes.py caminhoes --uf GO
```

Buscar pa carregadeira:

```bash
python3 radar_leiloes.py "pa" carregadeira
```

Buscar motoniveladora:

```bash
python3 radar_leiloes.py motoniveladora
```

## Fluxo da IA

1. Buscar no mapa os eventos provaveis.
2. Abrir os links dos leiloeiros.
3. Filtrar lotes com maquina, modelo, ano, horimetro e local.
4. Comparar com preco de mercado.
5. Calcular custo de compra: lance, comissao, taxa, frete e risco.
6. Classificar: entra, so barato, ou nao compensa.

## Atualizar o mapa

Quando o mapa for atualizado, rode:

```bash
python3 atualizar_radar_leiloes.py
```

Esse comando baixa o KML completo do mapa e recria:

- `radar_leiloes_eventos_futuros.csv`
- `radar_leiloes_eventos_todos.csv`
- `radar_leiloes_patios.csv`
- `radar_leiloes_base_completa.csv`
- `radar_leiloes_resumo.json`

Depois da atualizacao, use o buscador normalmente:

```bash
python3 radar_leiloes.py maquinas --uf MG
```

## Atualizar site completo

Para atualizar tudo que aparece no GitHub Pages:

```bash
python3 atualizar_radar_leiloes.py --workers 24
python3 indexador_lotes.py --delay 0 --workers 16
python3 gerar_site_github.py
```

Se um leiloeiro bloquear a leitura dos lotes, o evento continua aparecendo na busca.

A atualizacao tenta ler sites, PDFs e editais. Quando encontra data e horario confiaveis, usa essa informacao no lugar da data do mapa. Os horarios ficam no formato 24 horas.
