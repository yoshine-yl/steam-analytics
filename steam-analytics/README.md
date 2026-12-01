# Steam Analytics

Dashboard interativo de jogos da Steam, com Pandas, Plotly Express e Dash. O objetivo é explorar preços, avaliações, gêneros, plataformas e lançamentos.

## Dados

Fonte: [Steam Store Games – Nik Davis (Kaggle)](https://www.kaggle.com/datasets/nikdavis/steam-store-games).
O arquivo `steam.csv` original está em `data/dataset_original.csv`: 27.075 linhas, 18 colunas, dados históricos até maio de 2019. Os preços originais estão em GBP. O dashboard exibe valores convertidos para BRL usando a cotação fixa ilustrativa de £ 1 = R$ 7,00. A conversão não usa uma cotação atual e não representa os preços oficiais da Steam brasileira. O limite inferior de proprietários é uma estimativa, não uma contagem exata de vendas.

## Pré-processamento

- RP01: `head`, `info`, `describe`, `isna().sum`, `duplicated` e `value_counts` exploram o CSV.
- RP02: 1 desenvolvedora e 14 publicadoras ausentes foram identificadas; preenchimento com “Não informado” preserva os jogos. Seis publicadoras compostas apenas por espaços também foram corrigidas. Registros sem dados essenciais seriam descartados; não houve perda de linhas.
- RP03: nenhuma linha inteiramente duplicada foi encontrada. `drop_duplicates` previne duplicatas. Nomes repetidos não são removidos, pois IDs diferentes representam registros distintos.
- RP04: conversão da data e extração do limite inferior da faixa de proprietários com `str.extract` e `astype`.
- RP05: ano, aprovação percentual, tipo de preço e `preco_brl` são derivados das colunas existentes. O preço original em GBP permanece na coluna `preco`; a nova coluna é calculada multiplicando o valor original pela cotação fixa e arredondando para duas casas decimais.
- RP06: espaços externos removidos, plataformas padronizadas e colunas renomeadas em português.
- RP07: seis colunas não utilizadas na análise foram removidas.
- RP08/RP09: `preparar_dados` reúne as etapas, retorna o DataFrame e grava `dataset_limpo.csv` sem índice (27.075 linhas e 17 colunas).
- Extra: `split` e `explode` permitem contar cada gênero separadamente sem duplicar jogos nos KPIs.

## Executar

Com Python 3.10 ou superior, abra o terminal nesta pasta:

```sh
python -m pip install -r requirements.txt
python app.py
```

Abra http://127.0.0.1:8050 no navegador. Para executar somente a limpeza: `python preprocessamento.py`.

## Dashboard

Quatro filtros: gênero, plataforma, tipo de preço e intervalo de anos. Um callback recebe quatro valores e retorna sete resultados: três indicadores e quatro gráficos (barras, linha, pizza e dispersão). O preço médio e o gráfico de dispersão utilizam `preco_brl`. A aprovação média é a média simples das porcentagens individuais dos jogos. A limpeza é realizada na inicialização, nunca no callback. Filtros sem resultados exibem mensagem e indicadores vazios.

## Integrantes
- Elys Anjos
- Gabriel Fank

## Uso de IA

ChatGPT auxiliou na elaboração do código como orientador, README, código CSS.
