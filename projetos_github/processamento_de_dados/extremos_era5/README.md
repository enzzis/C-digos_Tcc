# Comparação de Precipitação ERA5 x Observações Convencionais

Este script extrai precipitação acumulada do **ERA5** em subgrades 3×3 e 5×5 ao redor de estações meteorológicas, faz o somatório diário, e compara com dados de observações convencionais em arquivos `.txt`.

---

## 📂 Estrutura dos Dados

### Entrada
- **ERA5**: arquivo NetCDF (`chuva_ERA5_1990_2025.nc`) com variável `tp` (Total Precipitation) em **m**.
- **Observações**: arquivos `.txt` com colunas:
  - `Data Medicao`
  - `PRECIPITACAO TOTAL, DIARIO(mm)`

### Saída
- Arquivos `.csv` (um por estação) com colunas:
  - `data`: data da medição
  - `prec_obs`: precipitação observada
  - `ponto_1, ponto_2, ...`: valores de cada ponto da subgrade 5×5 do ERA5 (em mm/dia).

> **Obs.:** a subgrade 3×3 também é calculada a partir dos limites definidos no código, mas este script atual salva apenas os pontos da 5×5.

---

## ⚙️ Funcionalidade

1. **Carregamento do ERA5**
   - Lê arquivo NetCDF.
   - Converte `tp` de metros para milímetros (`* 1000`).

2. **Carregamento das Observações**
   - Lê todos os arquivos `.txt` na pasta definida.
   - Padroniza nomes de colunas e formata as datas.

3. **Extração da Subgrade**
   - Para cada estação, calcula limites de latitude/longitude para:
     - Subgrade **3×3** (±1 passo de grade).
     - Subgrade **5×5** (±2 passos de grade).
   - Seleciona os pontos mais próximos (`method='nearest'`).

4. **Processamento dos Pontos**
   - Converte o acumulado do ERA5 para precipitação diária com `resample('1D').sum()`.
   - Armazena cada ponto como uma coluna (`ponto_1`, `ponto_2`, etc.).

5. **Comparação**
   - Filtra ERA5 apenas para datas com observação.
   - Faz `merge` entre as observações e os pontos da subgrade.
   - Salva em CSV.

---

## 🚀 Como Rodar

1. **Instale as dependências**
   ```bash
   pip install xarray pandas netCDF4

2. **Defina os caminhos no início do script**:

arq_nc: arquivo ERA5.

arquivos_txt: pasta com dados observados.

caminho_saida: pasta para salvar resultados.

3. **Execute o script**

pyhton seu_script.py

4. **Verifique os resultados**

Arquivos .csv na pasta de saída.

Cada linha representa uma data com observação e seus valores no ERA5.

---

Licença
Este projeto está licenciado sob a Licença Apache 2.0 — veja o arquivo LICENSE para detalhes.

Contato
Para dúvidas ou sugestões, entre em contato com Enzo Fernandes Gaddo.

enzofg249@gmail.com