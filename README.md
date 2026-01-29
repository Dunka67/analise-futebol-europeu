# Análise de Gols no Futebol Europeu: Pé Direito vs. Esquerdo

Este projeto analisa a discrepância entre gols marcados por destros e canhotos nas principais ligas europeias através de dados.

## Objetivo
Construir um pipeline ETL capaz de processar grandes volumes de eventos de partidas, filtrar finalizações convertidas em gols e segmentá-las pela parte do corpo utilizada.

## Tecnologias
- **Python**: Linguagem principal
- **Pandas**: Manipulação de dados
- **Matplotlib**: Visualização gráfica

## Resultados
Análise de 200.000+ eventos revelou:
- Gols de pé direito: 13.451 
- Gols de pé esquerdo: 6.758
- Gols de cabeça: terceira força significativa

## Estrutura
- `app.py` - Script de limpeza, filtragem e cálculos
- `data/` - Datasets brutos (não inclusos por tamanho)
- `grafico_gols.png` - Visualização dos resultados

---
**Autor:** Wesley Siqueira Norato