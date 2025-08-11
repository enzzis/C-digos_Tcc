# -*- coding: utf-8 -*-
"""
Created on Sat Jun 28 17:36:41 2025

@author: Enzo
"""

import cdsapi
import os
from time import sleep

# ⚙️ CONFIGURE AQUI O BLOCO DE ANOS QUE DESEJA BAIXAR:
ANO_INICIO = 1990
ANO_FIM = 2024

# Inicializa o cliente CDS API
c = cdsapi.Client()

# Diretório de saída
output_dir = "dados_chuva_era5"
os.makedirs(output_dir, exist_ok=True)

# Parâmetros fixos
dataset = "reanalysis-era5-single-levels"
meses = [f"{m:02d}" for m in range(1, 13)]
base_request = {
    "product_type": "reanalysis",
    "variable": ["total_precipitation"],
    "day": [f"{d:02d}" for d in range(1, 32)],
    "time": [f"{h:02d}:00" for h in range(24)],
    "format": "grib",
    "area": [-26, -55, -32, -49]  # Sul do Brasil
}

# Loop por ano e mês no intervalo desejado
for ano in range(ANO_INICIO, ANO_FIM + 1):
    for mes in meses:
        output_file = os.path.join(output_dir, f"chuva_{ano}_{mes}.grib")

        if os.path.exists(output_file):
            print(f"✓ Já existe: {output_file}")
            continue

        print(f"⬇️ Baixando {ano}-{mes}...")

        # Monta a requisição específica
        request = base_request.copy()
        request["year"] = str(ano)
        request["month"] = mes

        try:
            c.retrieve(dataset, request, output_file)
            print(f"✅ Salvo: {output_file}")
            sleep(1)
        except Exception as e:
            print(f"❌ Erro em {ano}-{mes}: {e}")
