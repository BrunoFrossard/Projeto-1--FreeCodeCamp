import pandas as pd

def dados_demograficos():
    colunas = [
        "idade", "tipo_trabalho", "fnlwgt", "educacao", "educacao_num",
        "estado_civil", "ocupacao", "relacionamento", "raca", "sexo",
        "ganho_capital", "perda_capital", "horas_por_semana", "pais_natal", "salario"
    ]

    df = pd.read_csv('adult.data.csv', names=colunas, skipinitialspace=True)

    contagem_raca = df['raca'].value_counts().to_dict()
    idade_media_homens = round(df[df['sexo'] == 'Male']['idade'].mean(), 1)
    porcentagem_bacharel = round((df['educacao'] == 'Bachelors').mean() * 100, 1)

    educacao_avancada = df['educacao'].isin(['Bachelors', 'Masters', 'Doctorate'])
    avancada_rica = round((df[educacao_avancada]['salario'] == '>50K').mean() * 100, 1)

    educacao_basica = ~educacao_avancada
    basica_rica = round((df[educacao_basica]['salario'] == '>50K').mean() * 100, 1)

    horas_minimas = df['horas_por_semana'].min()
    min_trabalhadores = df[df['horas_por_semana'] == horas_minimas]
    porcentagem_rica_min = round((min_trabalhadores['salario'] == '>50K').mean() * 100, 1)

    pais_counts = df.groupby('pais_natal')['salario'].value_counts(normalize=True).unstack(fill_value=0)
    porcentagem_rica_pais = (pais_counts['>50K'] * 100).round(1)
    pais_maior_renda = porcentagem_rica_pais.idxmax()
    maior_renda_porcentagem = porcentagem_rica_pais.max()

    india_rica = df[(df['pais_natal'] == 'India') & (df['salario'] == '>50K')]
    ocupacao_top_india = india_rica['ocupacao'].mode()[0]

    return {
        'contagem_raca': contagem_raca,
        'idade_media_homens': idade_media_homens,
        'porcentagem_bacharel': porcentagem_bacharel,
        'avancada_rica': avancada_rica,
        'basica_rica': basica_rica,
        'horas_minimas': horas_minimas,
        'porcentagem_rica_min': porcentagem_rica_min,
        'pais_maior_renda': pais_maior_renda,
        'maior_renda_porcentagem': maior_renda_porcentagem,
        'ocupacao_top_india': ocupacao_top_india
    }

if __name__ == "__main__":
    resultados = dados_demograficos()
    for chave, valor in resultados.items():
        if isinstance(valor, dict):
            print(f"{chave}:")
            for k, v in valor.items():
                print(f"  {k}: {v}")
        else:
            print(f"{chave}: {valor}")
