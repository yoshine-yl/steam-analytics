from pathlib import Path
import pandas as pd

PASTA = Path(__file__).resolve().parent / 'data'

COTACAO_GBP_BRL = 7.00

def preparar_dados(caminho):
    df = pd.read_csv(caminho)

    print(df.head())
    df.info()
    print(df.describe())
    print('Ausentes:', df.isna().sum())
    print('Duplicados:', df.duplicated().sum())
    print(df['platforms'].value_counts())

    df = df.dropna(subset=['appid', 'name', 'release_date', 'price'])
    df = df.drop_duplicates()
    df = df.fillna({'developer': 'Não informado', 'publisher': 'Não informado'})

    for coluna in df.select_dtypes(include='object').columns:
        df[coluna] = df[coluna].str.strip()
    df[['developer', 'publisher']] = df[['developer', 'publisher']].replace('', 'Não informado')

    df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
    df = df.dropna(subset=['release_date'])
    df['donos_minimos'] = df['owners'].str.extract(r'^(\d+)')[0].astype(int)
    df['ano'] = df['release_date'].dt.year
    total = df['positive_ratings'] + df['negative_ratings']
    df['aprovacao'] = (100 * df['positive_ratings'] / total.replace(0, float('nan'))).round(2)
    df['tipo_preco'] = 'Pago'
    df.loc[df['price'] == 0, 'tipo_preco'] = 'Gratuito'
    df['platforms'] = df['platforms'].str.replace('windows', 'Windows').str.replace('mac', 'macOS').str.replace('linux', 'Linux')
    df = df.rename(columns={
        'appid': 'id', 'name': 'nome', 'release_date': 'data_lancamento',
        'developer': 'desenvolvedora', 'publisher': 'publicadora',
        'platforms': 'plataformas', 'genres': 'generos', 'price': 'preco',
        'positive_ratings': 'avaliacoes_positivas', 'negative_ratings': 'avaliacoes_negativas',
        'average_playtime': 'tempo_medio', 'owners': 'faixa_donos'
    })
    df = df.drop(columns=['english', 'required_age', 'categories', 'steamspy_tags', 'achievements', 'median_playtime'])
    # Preço em reais
    df['preco_brl'] = (df['preco'] * COTACAO_GBP_BRL).round(2)
    df.to_csv(PASTA / 'dataset_limpo.csv', index=False)
    return df

if __name__ == '__main__':
    preparar_dados(PASTA / 'dataset_original.csv')
