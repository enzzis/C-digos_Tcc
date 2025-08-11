# -*- coding: utf-8 -*-
"""
Created on Sat Aug  9 15:46:52 2025

@author: Enzo
"""

import pandas as pd
import matplotlib.pyplot as plt
import glob
import os

# Lista de arquivos txt para salvar os eventos extremos
lista_txt = ['bom_jesus_extremos_diarios.txt',
             'caxias_extremos_diarios.txt',
             'cruz_alta_extremos_diarios.txt',
             'porto_alegre_extremos_diarios.txt',
             'santa_maria_extremos_diarios.txt']

# Caminho para salvar arquivos txt e csv
caminho_saida_extremos = r'C:\Users\Enzo\OneDrive\Desktop\python\projetos_github\processamento_de_dados\TCC_scripts\extremos_diarios'
caminho_saida_normais = r'C:\Users\Enzo\OneDrive\Desktop\python\projetos_github\processamento_de_dados\TCC_scripts\climatologia_estacoes'

# Pasta onde estão os arquivos diários e mensais
caminho_diarios = r'C:\Users\Enzo\OneDrive\Desktop\python\projetos_github\processamento_de_dados\TCC_scripts\dados_convencionais_60_25_diarios'
caminho_mensais = r'C:\Users\Enzo\OneDrive\Desktop\python\projetos_github\processamento_de_dados\TCC_scripts\dados_convencionais_60_25_mensal'

# Listas de arquivos CSV
arquivos_diarios = glob.glob(caminho_diarios + '/*.csv')
arquivos_mensais = glob.glob(caminho_mensais + '/*.csv')

# ---------------------------
# Identificar e salvar extremos de precipitação diária >= 100 mm
# ---------------------------

for i in range(len(arquivos_diarios)):
    tabelaTemp = pd.read_csv(arquivos_diarios[i], delimiter=';', decimal=',', skiprows=10, engine='python')
    tabelaTemp['Data Medicao'] = pd.to_datetime(tabelaTemp['Data Medicao'])
    tabelaTemp['Ano_Num'] = tabelaTemp['Data Medicao'].dt.year

    # Filtra precipitação diária >= 100 mm
    df_quantil = tabelaTemp[tabelaTemp['PRECIPITACAO TOTAL, DIARIO(mm)'] >= 100]
    # Filtra pelo período 1990-2024
    filtro = df_quantil[(df_quantil['Ano_Num'] >= 1990) & (df_quantil['Ano_Num'] <= 2024)]

    print(f"{os.path.basename(arquivos_diarios[i])} - Eventos extremos encontrados: {len(filtro)}")

    # Salva arquivo txt com os dados extremos
    os.makedirs(caminho_saida_extremos, exist_ok=True)
    filtro.to_csv(os.path.join(caminho_saida_extremos, lista_txt[i]), index=False, encoding='utf-8')


# ---------------------------
# Calcular e plotar médias mensais e desvios padrão, salvar CSVs de normais climáticas
# ---------------------------
meses = ['JAN','FEV','MAR','ABR','MAI','JUN','JUL','AGO','SET','OUT','NOV','DEZ']
lista_csv = ['normal_bom_jesus.csv','normal_caxias.csv','normal_cruz_alta.csv','normal_porto_alegre.csv','normal_santa_maria.csv']

os.makedirs(caminho_saida_normais, exist_ok=True)

for i in range(len(arquivos_mensais)):
    tabelaTemp = pd.read_csv(arquivos_mensais[i], delimiter=';', decimal=',', skiprows=10, engine='python')
    tabelaTemp['Data Medicao'] = pd.to_datetime(tabelaTemp['Data Medicao'])
    tabelaTemp['Ano_Num'] = tabelaTemp['Data Medicao'].dt.year

    filtro = tabelaTemp[(tabelaTemp['Ano_Num'] >= 1990) & (tabelaTemp['Ano_Num'] <= 2024)]

    lista_medias = []
    lista_desvios = []

    # Calcular média e desvio padrão para cada mês
    for mes in range(1, 13):
        dados_mes = filtro[filtro['Data Medicao'].dt.month == mes]['PRECIPITACAO TOTAL, MENSAL(mm)']
        lista_medias.append(dados_mes.mean())
        lista_desvios.append(dados_mes.std())

    # Criar DataFrame com médias e desvios
    valores = pd.DataFrame({
        'PRECIPITACAO_TOTAL_MENSAL(mm)': lista_medias,
        'Desvio_Padrao': lista_desvios
    }, index=meses)

    nome_estacao = os.path.basename(arquivos_mensais[i]).replace('.csv', '')
    print(f"Desvio padrão mensal de {nome_estacao}:")
    print(valores['Desvio_Padrao'])

    # Plot gráfico de barras com desvio padrão
    plt.figure(figsize=(12,6))
    plt.bar(valores.index, valores['PRECIPITACAO_TOTAL_MENSAL(mm)'],
            yerr=valores['Desvio_Padrao'], capsize=5,
            color='skyblue', edgecolor='black')
    plt.ylim(0, 400)
    plt.ylabel('Precipitação [mm]')
    plt.title(f'Médias mensais e desvio padrão - {nome_estacao} (1990-2024)')
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    # Salvar CSV com as normais climáticas mensais
    valores.to_csv(os.path.join(caminho_saida_normais, lista_csv[i]), encoding='utf-8')

