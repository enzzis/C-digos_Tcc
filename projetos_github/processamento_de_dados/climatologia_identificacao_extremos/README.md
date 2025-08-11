# Análise de Precipitação no RS (1990–2024)

Projeto desenvolvido para o meu Trabalho de Conclusão de Curso em que foi feita a análise 
e de dados de precipitação provenientes da observação e identificação de extremos de precipitação,
para enfim comparação com reanálise do ERA5 para locais no Rio Grande do Sul.  
O objetivo é identificar padrões, tendências e discrepâncias entre as fontes de dados, utilizando Python e bibliotecas científicas.

## 📊 Tecnologias utilizadas
- Python 3.x
- Pandas
- NumPy
- Matplotlib
- Cartopy
- SciPy
- Xarray
- Requests (para consumo de APIs)

## ⚙️ Funcionalidades
- Leitura e tratamento de dados meteorológicos
- Geração de subgrades de 3x3 e 5x5 em torno de coordenadas fixas
- Cálculo de estatísticas descritivas
- Visualização em gráficos, tabelas e mapas com isolinhas


## 📂 Estrutura do projeto

precipitacao_RS/
│── climatologia_identificacao_extremos_estacoes.py # Script para climatologia e identificação dos extremos
│── *utils.py # Funções auxiliares
│── dados/ # Dados de entrada (não incluídos no repositório)
│── saidas/ # resultados gerados
│── requirements.txt # Lista de bibliotecas necessárias
└── README.md # Documentação do projeto

---

## 🚀 Como executar
1. Clone o repositório:
bash
git clone https://github.com/enzzis/precipitacao_RS.git

2. Entre na pasta do projeto: 
cd mapas_precipitacao_RS

3. Instale as dependências:
   pip install -r requirements.txt

4. Execute os scripts nesta ordem:
   python climatologia_identificacao_extremos_estacoes.py
   python **.py ....
"""
---

Exemplos de saída
arquivos .txt
Gráficos da climatologia e variabilidade de chuva
Mapa de precipitação observada e reanalise
(imagens/exemplo_mapa.png)

---
Licença
Este projeto está licenciado sob a Licença Apache 2.0 — veja o arquivo LICENSE para detalhes.

Contato
Para dúvidas ou sugestões, entre em contato com Enzo Fernandes Gaddo.

enzofg249@gmail.com