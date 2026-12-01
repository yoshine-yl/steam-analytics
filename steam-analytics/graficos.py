import pandas as pd
import plotly.express as px

# Filtra os dados
def filtrar_dados(df, genero, plataforma, periodo, tipo):
    filtrado = df.copy()
    if genero != 'Todos':
        filtrado = filtrado[filtrado['generos'].str.split(';').apply(lambda lista: genero in lista)]
    if plataforma != 'Todas':
        filtrado = filtrado[filtrado['plataformas'].str.split(';').apply(lambda lista: plataforma in lista)]
    filtrado = filtrado[filtrado['ano'].between(periodo[0], periodo[1])]
    if tipo != 'Todos':
        filtrado = filtrado[filtrado['tipo_preco'] == tipo]
    return filtrado

# Mensagem caso não encontre jogos
def grafico_vazio(titulo):
    fig = px.scatter(title=titulo)
    fig.add_annotation(text='Nenhum dado encontrado', x=0.5, y=0.5, xref='paper', yref='paper', showarrow=False)
    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False)
    return fig

# Calcula os dados e gera os graficos
def gerar_graficos(df):
    titulos = ['Jogos por gênero (10 maiores)', 'Lançamentos por ano', 'Jogos gratuitos e pagos', 'Preço e aprovação']
    if df.empty:
        return ('0', '—', '—', *[grafico_vazio(t) for t in titulos])

    generos = df['generos'].str.split(';').explode().value_counts().head(10)
    generos = generos.rename_axis('genero').reset_index(name='quantidade')
    anos = df.groupby('ano').size().reset_index(name='quantidade')
    tipos = df['tipo_preco'].value_counts().rename_axis('tipo').reset_index(name='quantidade')

    barras = px.bar(generos, x='genero', y='quantidade', title=titulos[0], labels={'genero': 'Gênero', 'quantidade': 'Jogos'})
    linha = px.line(anos, x='ano', y='quantidade', markers=True, title=titulos[1], labels={'ano': 'Ano', 'quantidade': 'Jogos'})
    pizza = px.pie(tipos, names='tipo', values='quantidade', title=titulos[2], labels={'tipo': 'Tipo', 'quantidade': 'Jogos'})
    dispersao = px.scatter(df, x='preco_brl', y='aprovacao', hover_name='nome', opacity=0.5, title=titulos[3], labels={'preco_brl': 'Preço (R$)', 'aprovacao': 'Aprovação (%)', 'nome': 'Jogo'})

    dispersao.update_xaxes(tickprefix='R$ ')
    dispersao.update_traces(hovertemplate='<b>%{hovertext}</b><br>Preço: R$ %{x:.2f}<br>Aprovação: %{y:.2f}%<extra></extra>')

    for fig in [barras, linha, pizza, dispersao]:
        fig.update_layout(template='plotly_dark', separators=',.', paper_bgcolor='#17263a', plot_bgcolor='#17263a', margin=dict(l=45, r=20, t=65, b=55))
    total = f'{len(df):,}'.replace(',', '.')
    preco = f'R$ {df["preco_brl"].mean():,.2f}'.replace(',', '_').replace('.', ',').replace('_', '.')
    aprovacao = f'{df["aprovacao"].mean():.1f}%'.replace('.', ',') if df['aprovacao'].notna().any() else '—'
    return total, preco, aprovacao, barras, linha, pizza, dispersao
