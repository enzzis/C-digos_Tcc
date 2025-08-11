import glob
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from scipy.interpolate import RBFInterpolator
import geopandas as gpd
from shapely.geometry import Point
import re

# --- Carrega a tabela com as estações automáticas ---
estacoes = pd.read_csv(
    r"C:\Users\Enzo\OneDrive\Desktop\python\projetos_github\mapas\era5_obs_2_maio_2024\estacao\estacao_automatica.csv",
    delimiter=';',
    decimal=','
)

# --- Lista os arquivos CSV com dados de chuva ---
chuva = glob.glob(r'C:\Users\Enzo\OneDrive\Desktop\python\projetos_github\mapas\era5_obs_2_maio_2024\dados\*.csv')

# --- Função para extrair número entre parênteses no nome do arquivo ---
def extrair_numero(caminho):
    match = re.search(r'\((\d+)\)', caminho)
    return int(match.group(1)) if match else 0  # arquivos sem número ficam antes na ordenação

# Ordena os arquivos usando a função acima
arquivos_ordenados = sorted(chuva, key=extrair_numero)

# Atualiza variável chuva com a lista ordenada de arquivos
chuva = arquivos_ordenados

# --- Seleciona apenas as estações do estado RS ---
estacao_rs = estacoes[estacoes['SG_ESTADO'] == 'RS']

# --- Remove as cidades indesejadas da lista de estações (nao tiveram dados sobre o evento) ---
cidades_remover = ['ENCRUZILHADA DO SUL', 'SAO GABRIEL', 'SAO JOSE DOS AUSENTES']
estacao_rs_filtrado = estacao_rs[~estacao_rs['DC_NOME'].isin(cidades_remover)].reset_index(drop=True)

# --- Monta DataFrame que relaciona estações e seus arquivos de chuva ---
df_estacoes_arquivos = pd.DataFrame({
    'nome': estacao_rs_filtrado['DC_NOME'],
    'latitude': estacao_rs_filtrado['VL_LATITUDE'],
    'longitude': estacao_rs_filtrado['VL_LONGITUDE'],
    'caminho_csv': chuva
})

print(df_estacoes_arquivos.head())  # Confirmação visual dos dados

# --- Processa dados de chuva para cada estação ---
dados_chuva = []
for i in range(len(df_estacoes_arquivos)):
    tabela = pd.read_csv(df_estacoes_arquivos.loc[i, 'caminho_csv'], delimiter=";", decimal=',')

    # Ajusta hora para inteiro, eliminando minutos
    tabela['Hora (UTC)'] = tabela['Hora (UTC)'] // 100

    # Cria coluna datetime combinando data e hora
    tabela['tempo'] = tabela['Data'] + ' ' + tabela['Hora (UTC)'].astype(int).astype(str)
    tabela['datas'] = pd.to_datetime(tabela['tempo'], format='%d/%m/%Y %H')

    # Usa coluna datetime como índice e remove colunas desnecessárias
    tabela.set_index('datas', inplace=True)
    tabela.drop(columns=['Data', 'Hora (UTC)', 'tempo'], inplace=True)

    # Filtra dados do dia 02/05/2024
    dados_dia = tabela.loc[tabela.index.date == pd.to_datetime('2024-05-02').date()]

    # Soma a chuva acumulada nesse dia (0.0 se não houver dados)
    acumulado = dados_dia['Chuva (mm)'].sum() if not dados_dia.empty else 0.0

    # Pega latitude e longitude da estação correspondente
    lat = df_estacoes_arquivos.loc[i, 'latitude']
    lon = df_estacoes_arquivos.loc[i, 'longitude']

    # Adiciona ao resultado
    dados_chuva.append({
        'estacao': df_estacoes_arquivos.loc[i, 'nome'],
        'latitude': lat,
        'longitude': lon,
        'chuva': acumulado
    })

# Converte para DataFrame
df_temp = pd.DataFrame(dados_chuva)

# --- Preparação para interpolação ---

# Coleta arrays de coordenadas e valores de chuva
lon = df_temp['longitude'].values
lat = df_temp['latitude'].values
chuva = df_temp['chuva'].values

# Cria grade regular para interpolação
lon_grid = np.linspace(-58, -49, 200)
lat_grid = np.linspace(-35, -27, 200)
lon_mesh, lat_mesh = np.meshgrid(lon_grid, lat_grid)

# Monta array de pontos e valores para interpolador RBF
pontos = np.column_stack((lon, lat))
valores = chuva

# Cria interpolador RBF com kernel multiquadric para suavidade
rbf = RBFInterpolator(pontos, valores, kernel='multiquadric', epsilon=2)

# Interpola valores na grade criada
pontos_grade = np.column_stack((lon_mesh.ravel(), lat_mesh.ravel()))
chuva_rbf = rbf(pontos_grade).reshape(lon_mesh.shape)

# --- Máscara para limitar a interpolação ao estado do RS ---

# Lê shapefile do Brasil e filtra RS
shapefile_path = r"C:\Users\Enzo\Downloads\BR_UF_2024\BR_UF_2024.shp"
estados = gpd.read_file(shapefile_path)
rs = estados[estados['SIGLA_UF'] == 'RS']

# Obtém polígono unificado do RS
poligono_rs = rs.geometry.unary_union

# Cria lista de pontos shapely para grade
pontos_grade_shapely = [Point(x, y) for x, y in zip(lon_mesh.ravel(), lat_mesh.ravel())]

# Cria máscara booleana indicando pontos dentro do RS
mask_rs = np.array([poligono_rs.contains(p) for p in pontos_grade_shapely])

# Aplica máscara: fora do RS recebe np.nan
chuva_rbf_masked = chuva_rbf.ravel().copy()
chuva_rbf_masked[~mask_rs] = np.nan
chuva_rbf_masked = chuva_rbf_masked.reshape(lon_mesh.shape)

# --- Plotagem com Cartopy ---

fig, ax = plt.subplots(figsize=(10, 10), subplot_kw={'projection': ccrs.PlateCarree()})

# Adiciona feições do mapa
ax.add_feature(cfeature.BORDERS, linestyle=':')
ax.add_feature(cfeature.COASTLINE)
ax.add_feature(cfeature.LAND, facecolor='white')
ax.add_feature(cfeature.OCEAN, facecolor='lightblue')

# Plota o contorno do RS
rs.boundary.plot(ax=ax, edgecolor='black', linewidth=1, transform=ccrs.PlateCarree())

# Define limites da visualização para RS
ax.set_extent([-58, -49, -34.5, -27], crs=ccrs.PlateCarree())

# Adiciona linhas de grade com labels nas bordas esquerda e inferior
gl = ax.gridlines(draw_labels=True, linewidth=0.5, color='gray', alpha=0.5, linestyle='--')
gl.top_labels = False
gl.right_labels = False
gl.xlocator = plt.FixedLocator(np.arange(-58, -48, 1))
gl.ylocator = plt.FixedLocator(np.arange(-35, -26, 1))
gl.xlabel_style = {'size': 10, 'color': 'black'}
gl.ylabel_style = {'size': 10, 'color': 'black'}

# Plota mapa de contornos preenchidos da chuva interpolada
contorno = ax.contourf(lon_mesh, lat_mesh, chuva_rbf_masked, levels=np.linspace(0, 230, 16), cmap='Blues', alpha=0.8)

# Plota pontos das estações
ax.scatter(lon, lat, c='black', s=20, zorder=10)

# Adiciona nomes das estações no mapa
for i, row in df_temp.iterrows():
    ax.text(row['longitude'] + 0.05, row['latitude'] + 0.05,
            f"{row['estacao']}", fontsize=8)

# Barra de cores
cbar = plt.colorbar(contorno, ax=ax, orientation='vertical', pad=0.02)
cbar.set_label('Chuva acumulada (mm)', fontsize=20)

# Título do gráfico
plt.title('Chuva Acumulada Observada - 02/05/2024 (RS)', fontsize=20, color='black')

plt.tight_layout()
plt.show()
