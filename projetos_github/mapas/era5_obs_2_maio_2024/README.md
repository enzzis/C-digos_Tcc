# Análise e Visualização de Precipitação Acumulada - Rio Grande do Sul

Este repositório contém dois scripts em Python para análise e visualização de dados de precipitação acumulada no estado do Rio Grande do Sul (RS), Brasil, referentes ao dia 02/05/2024.

---

## 1. Script de Dados Convencionais - Estações Automáticas

### Descrição
Este script processa dados de estações automáticas de chuva no RS, extrai a precipitação acumulada diária de 02/05/2024, realiza interpolação espacial dos valores usando RBF (Radial Basis Function) e gera um mapa com isolinhas preenchidas e os pontos das estações.

### Funcionalidades
- Leitura dos arquivos CSV contendo dados horários das estações.
- Soma da precipitação para o dia 02/05/2024.
- Interpolação espacial usando RBF para criar um mapa contínuo.
- Máscara para limitar o mapa à área do RS.
- Plotagem do mapa com contorno do RS e pontos das estações.

### Uso
- Atualize os caminhos para os arquivos CSV e para o shapefile do RS no código.
- Execute o script em ambiente Python com as bibliotecas necessárias instaladas.

### Dependências
- pandas
- numpy
- matplotlib
- cartopy
- geopandas
- shapely
- scipy

---

## 2. Script de Dados ERA5 - NetCDF

### Descrição
Este script processa dados de precipitação do ERA5 em formato NetCDF, soma a precipitação diária para o dia 02/05/2024, aplica máscara para limitar os dados ao estado do RS usando shapefile, e gera um mapa rasterizado da precipitação acumulada.

### Funcionalidades
- Leitura de arquivo NetCDF contendo precipitação acumulada horária.
- Reamostragem para somatório diário.
- Aplicação de máscara espacial baseada no polígono do RS.
- Plotagem do mapa com projeção cartográfica e contorno do RS.

### Uso
- Atualize o caminho para o arquivo NetCDF e o shapefile no código.
- Execute o script em ambiente Python com as bibliotecas necessárias instaladas.

### Dependências
- xarray
- numpy
- matplotlib
- cartopy
- geopandas
- rasterio

---

## Instruções Gerais

1. Atualize no script os caminhos para:
   - Arquivo NetCDF do ERA5
   - Arquivo das estações meteorológicas automáticas
   - Arquivos com dados das estações
   - Shapefile do estado do RS

### Instalação de dependências
Recomenda-se usar um ambiente virtual (virtualenv, conda) e instalar as bibliotecas via pip:

    pip install pandas numpy matplotlib cartopy geopandas shapely scipy xarray rasterio

# Execute os scripts

    python script_dados_convencionais.py
    python script_era5_netCDF.py

#Dados
Os arquivos CSV devem conter dados horários de precipitação das estações.

O arquivo NetCDF deve conter dados horários do ERA5 para a variável de precipitação total.

O shapefile do Brasil (com divisões estaduais) deve estar disponível localmente.

---

Licença
Este projeto está licenciado sob a Licença Apache 2.0 — veja o arquivo LICENSE para detalhes.

Contato
Para dúvidas ou sugestões, entre em contato com Enzo Fernandes Gaddo.

enzofg249@gmail.com