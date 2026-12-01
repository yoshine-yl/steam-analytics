from dash import Dash, html, dcc, Input, Output
from preprocessamento import preparar_dados, PASTA, COTACAO_GBP_BRL
from graficos import filtrar_dados, gerar_graficos

df = preparar_dados(PASTA / 'dataset_original.csv')
app = Dash(__name__)
app.title = 'Steam Analytics'
server = app.server

generos = sorted(df['generos'].str.split(';').explode().unique())
ano_min = int(df['ano'].min())
ano_max = int(df['ano'].max())
cotacao_texto = f'{COTACAO_GBP_BRL:.2f}'.replace('.', ',')

app.layout = html.Div([
    html.Header([
        html.H1('Steam Analytics'),
        html.P('Explore os preços, avaliações, gêneros e lançamentos dos jogos da Steam.'),
        html.A('Fonte: Steam Store Games (Kaggle, 2019)', href='https://www.kaggle.com/datasets/nikdavis/steam-store-games', target='_blank'),
    ]),
    html.Div([
        html.Div([html.Label('Gênero'), dcc.Dropdown(['Todos'] + generos, 'Todos', id='filtro-genero', clearable=False)]),
        html.Div([html.Label('Plataforma'), dcc.Dropdown(['Todas', 'Windows', 'macOS', 'Linux'], 'Todas', id='filtro-plataforma', clearable=False)]),
        html.Div([html.Label('Tipo de preço'), dcc.RadioItems(['Todos', 'Gratuito', 'Pago'], 'Todos', id='filtro-preco', inline=True)]),
        html.Div([html.Label('Período de lançamento'), dcc.RangeSlider(ano_min, ano_max, 1, value=[ano_min, ano_max], marks={ano: str(ano) for ano in range(ano_min, ano_max + 1) if ano % 5 == 0 or ano in [ano_min, ano_max]}, id='filtro-anos', allowCross=False)], className='periodo'),
    ], className='filtros'),
    html.Div([
        html.Div([html.P('Total de jogos'), html.H2(id='total-jogos')], className='indicador'),
        html.Div([html.P('Preço médio (R$)'), html.H2(id='preco-medio')], className='indicador'),
        html.Div([html.P('Aprovação média por jogo'), html.H2(id='aprovacao-media')], className='indicador'),
    ], className='indicadores'),
    html.Div([
        dcc.Graph(id='grafico-generos'),
        dcc.Graph(id='grafico-anos'),
        dcc.Graph(id='grafico-precos'),
        dcc.Graph(id='grafico-avaliacoes'),
    ], className='graficos'),
    html.Footer(f'Dados históricos de 2019. Um jogo pode pertencer a vários gêneros. Preços em reais convertidos com cotação fixa ilustrativa de £ 1 = R$ {cotacao_texto}. Não representam preços oficiais da Steam brasileira.'),
], className='painel')

# Atualiza todos os indicadores
@app.callback(
    Output('total-jogos', 'children'),
    Output('preco-medio', 'children'),
    Output('aprovacao-media', 'children'),
    Output('grafico-generos', 'figure'),
    Output('grafico-anos', 'figure'),
    Output('grafico-precos', 'figure'),
    Output('grafico-avaliacoes', 'figure'),
    Input('filtro-genero', 'value'),
    Input('filtro-plataforma', 'value'),
    Input('filtro-anos', 'value'),
    Input('filtro-preco', 'value'),
)
def atualizar_dashboard(genero, plataforma, periodo, tipo):
    filtrado = filtrar_dados(df, genero, plataforma, periodo, tipo)
    return gerar_graficos(filtrado)

if __name__ == '__main__':
    app.run(debug=False)
