# -*- coding: utf-8 -*-
"""
Created on Sun Aug 10 12:45:15 2025

@author: Enzo
"""

import xarray as xr
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
import geopandas as gpd
import rasterio.features
import numpy as np
import rasterio.transform

# --- Caminho para o arquivo NetCDF ---
arquivo_nc = r'C:\Users\Enzo\OneDrive\Desktop\python\projetos_github\mapas\era5_obs_2_maio_2024\dados\caso_02_05_24.nc'

# --- Abrir dataset NetCDF e selecionar variável 'tp' (precipitação total) ---
ds = xr.open_dataset(arquivo_nc)
ds = ds['tp'] * 1000  # Converter para mm (se original estiver em metros)

# --- Conferir tipo da coordenada 'valid_time' e renomear para 'time' para facilitar ---
print(ds.valid_time.dtype)  # Deve ser datetime64[ns] ou similar
ds = ds.rename({'valid_time': 'time'})

# --- Reamostrar dados para somatório diário ---
tp_diario = ds.resample(time='1D').sum()

# --- Conferir resumo dos dados diários ---
print(tp_diario)

# --- Selecionar dados do dia 02/05/2024 ---
dados_2maio = tp_diario.sel(time='2024-05-02')

# --- Ler shapefile do Brasil e filtrar apenas RS ---
shp = gpd.read_file(r'C:\Users\Enzo\Downloads\BR_UF_2024/BR_UF_2024.shp', crs="epsg:4326")
gdf_rs = shp[shp['SIGLA_UF'] == 'RS']

# --- Preparar grade de longitude e latitude para máscara ---
lon = ds.longitude.values
lat = ds.latitude.values
lon2d, lat2d = np.meshgrid(lon, lat)

# --- Criar transform raster para o rasterio ---
transform = rasterio.transform.from_bounds(
    lon.min(), lat.min(), lon.max(), lat.max(),
    lon2d.shape[1], lon2d.shape[0]
)

# --- Criar máscara booleana do RS ---
# True dentro do RS, False fora
mask = rasterio.features.geometry_mask(
    [feature["geometry"] for feature in gdf_rs.iterfeatures()],
    out_shape=lon2d.shape,
    transform=transform,
    invert=True
)

# --- Aplicar máscara aos dados do dia 2 de maio ---
dados_2maio_masked = dados_2maio.where(mask)

# --- Plotagem usando Cartopy ---

fig = plt.figure(figsize=(10, 8))
ax = plt.axes(projection=ccrs.PlateCarree())

# Define os limites aproximados do RS
ax.set_extent([-58, -48, -35, -27], crs=ccrs.PlateCarree())

# Adiciona feições do mapa: terra, costas e fronteiras
ax.add_feature(cfeature.LAND, facecolor='lightgray')
ax.coastlines(resolution='10m')
ax.add_feature(cfeature.BORDERS, linestyle=':')

# Linhas de grade com labels nas bordas esquerda e inferior
gl = ax.gridlines(draw_labels=True, dms=True, x_inline=False, y_inline=False)
gl.top_labels = False
gl.right_labels = False

# Plota a precipitação mascarada com colormap azul e barra de cor
mesh = dados_2maio_masked.plot(
    ax=ax,
    transform=ccrs.PlateCarree(),
    cmap='Blues',
    vmin=0,
    vmax=230,
    cbar_kwargs={'label': 'Precipitação acumulada (mm)'},
    rasterized=True  # Para melhor desempenho no plot
)

# Desenha contorno do RS sobre o mapa (sem preenchimento)
ax.add_geometries(
    gdf_rs.geometry,
    crs=ccrs.PlateCarree(),
    facecolor='none',
    edgecolor='black',
    linewidth=1.5
)

# Título do gráfico (mudei a cor para preta para melhor visibilidade com fundo claro)
plt.title('Precipitação acumulada no RS ERA5 - 02/05/2024', color='black')

plt.show()
