# -*- coding: utf-8 -*-
"""
Created on Sun Aug 10 11:41:46 2025

@author: Enzo
"""

import xarray as xr
import pandas as pd
import glob

# ========================
# CONFIGURAÇÕES
# ========================
# Caminho do arquivo NetCDF do ERA5
arq_nc = r'C:\Users\Enzo\OneDrive\Desktop\python\TCC\ArquivosScripts\dados_chuva_era5\chuva_ERA5_1990_2025.nc'

# Lista de coordenadas das estações
latitude = [-28.66944443, -29.1961111, -28.6261111,
            -30.05361111, -29.72472221]
longitude = [-50.44194444, -51.18638888, -53.61388888,
             -51.17472221, -53.72055554]

# Passo de grade do ERA5
lat_step = 0.25
lon_step = 0.25

# Extensão das subgrades
lat_range = 1  # ±1 passo → subgrade 3x3
lon_range = 1
# (Para 5x5 usamos ±2 passos)

# Lista de nomes para saída
lista_csv = [
    'comparacao_bom_jesus.csv',
    'comparacao_caxias.csv',
    'comparacao_cruz_alta.csv',
    'comparacao_porto_alegre.csv',
    'comparacao_santa_maria.csv'
]
lista_estacao = [
    'Bom_Jesus', 'Caxias_do_Sul', 'Cruz_Alta',
    'Porto_Alegre', 'Santa_Maria'
]

# Caminho para salvar os resultados
caminho_saida = r'C:\Users\Enzo\OneDrive\Desktop\python\projetos_github\processamento_de_dados\extremos_era5\comparacao_obs_era5/'

# ========================
# LEITURA DOS DADOS ERA5
# ========================
ds = xr.open_dataset(arq_nc)

# Converte de m para mm
chuva = ds["tp"] * 1000  # precipitação acumulada em mm

# ========================
# LEITURA DAS OBSERVAÇÕES
# ========================
arquivos_txt = glob.glob(r'C:\Users\Enzo\OneDrive\Desktop\python\projetos_github\processamento_de_dados\climatologia_identificacao_extremos\extremos_diarios\*.txt')
lista_obs = []

for arq_txt in arquivos_txt:
    df_txt = pd.read_csv(arq_txt, encoding='utf-8')

    # Padroniza nomes de colunas
    df_txt = df_txt.rename(columns={
        "Data Medicao": "data",
        "PRECIPITACAO TOTAL, DIARIO(mm)": "prec_obs"
    })

    # Converte para datetime
    df_txt['data'] = pd.to_datetime(df_txt['data'])

    # Mantém apenas colunas necessárias
    lista_obs.append(df_txt[['data', 'prec_obs']])

# ========================
# PROCESSAMENTO POR ESTAÇÃO
# ========================
for i in range(5):
    # ----- Coordenadas limites da subgrade 5x5 -----
    lat_inter_pos = latitude[i] + 2 * lat_range * lat_step
    lat_inter_neg = latitude[i] - 2 * lat_range * lat_step
    lon_inter_pos = longitude[i] + 2 * lon_range * lon_step
    lon_inter_neg = longitude[i] - 2 * lon_range * lon_step

    # ----- Coordenadas limites da subgrade 3x3 -----
    lat_inter_pos_2 = latitude[i] + lat_range * lat_step
    lat_inter_neg_2 = latitude[i] - lat_range * lat_step
    lon_inter_pos_2 = longitude[i] + lon_range * lon_step
    lon_inter_neg_2 = longitude[i] - lon_range * lon_step

    # ----- Extrai subgrade 5x5 -----
    subgrade = chuva.sel(
        latitude=[lat_inter_pos, lat_inter_pos_2,
                  latitude[i], lat_inter_neg_2,
                  lat_inter_neg],
        longitude=[lon_inter_neg, lon_inter_neg_2,
                   longitude[i], lon_inter_pos_2,
                   lon_inter_pos],
        method='nearest'
    )

    # Ordena lat/lon para garantir consistência
    subgrade = subgrade.sortby(['latitude', 'longitude'])

    # Lista para armazenar DataFrames de cada ponto
    dfs_pontos = []

    count = 1
    for lat in subgrade.latitude.values:
        for lon in subgrade.longitude.values:
            ponto = subgrade.sel(latitude=lat, longitude=lon)
            df = ponto.to_dataframe().reset_index()[["time", "tp"]]

            # Renomeia coluna com identificador do ponto
            df = df.rename(columns={"time": "data", "tp": f"ponto_{count}"})

            # Converte data para dia e soma precipitação diária
            df['data'] = pd.to_datetime(df['data']).dt.normalize()
            df = df.set_index('data').resample('1D').sum()

            dfs_pontos.append(df)
            count += 1

    # Junta todos os pontos num único DataFrame
    df_final = pd.concat(dfs_pontos, axis=1).reset_index()
    df_final.index = df_final['data']
    df_final.drop(columns='data', inplace=True)

    # ========================
    # FILTRA PARA DATAS OBSERVADAS
    # ========================
    df_era5_filtrado = df_final[df_final.index.isin(lista_obs[i]['data'])]

    # Merge ERA5 x Observações
    df_comparado = pd.merge(lista_obs[i], df_era5_filtrado,
                            on='data', how='inner')

    # Salva resultado (se quiser ativar)
    df_comparado.to_csv(caminho_saida + lista_csv[i], index=False, encoding='utf-8')

    
print("TUDO FEITO!!")
