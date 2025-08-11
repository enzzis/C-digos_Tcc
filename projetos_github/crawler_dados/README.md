# Downloader de Dados de Precipitação ERA5 - Sul do Brasil

Este script automatiza o download de dados de precipitação do reanálise ERA5 para a região Sul do Brasil, utilizando a API do Climate Data Store (CDS) do ECMWF.

---

## Funcionalidade

- Faz o download dos dados de **precipitação total horária** no formato GRIB.
- Baixa dados diários para cada mês e ano dentro do intervalo configurado.
- Salva os arquivos organizados por ano e mês em uma pasta local.

---

## Requisitos

- Python 3.x
- Biblioteca `cdsapi` (cliente da Climate Data Store)

---

## Instalação

1. Instale a biblioteca `cdsapi`:
   ```bash
   pip install cdsapi
   
2. Configure o arquivo de credenciais da CDS:

Crie o arquivo ~/.cdsapirc com seu API key da CDS.

Instruções em: https://cds.climate.copernicus.eu/api-how-to

3. Ajuste as variáveis:
ANO_INICIO = 1990
ANO_FIM = 2024

4. Basta rodar o script Python:
python seu_script.py

Licença
Este projeto está licenciado sob a Licença Apache 2.0 — veja o arquivo LICENSE para detalhes.

Contato
Para dúvidas ou sugestões, entre em contato com Enzo Fernandes Gaddo.

enzofg249@gmail.com
