# Case de Análise de M&A (Fusões e Aquisições)

## Visão Geral

Este projeto analisa empresas candidatas para aquisição, identificando quais são mais similares a empresas que já foram adquiridas com sucesso. A análise compara 18 empresas candidatas com 2 empresas que já foram adquiridas, usando diversos critérios e características de negócio.

## Objetivo

Encontrar as melhores oportunidades de aquisição, priorizando empresas que compartilham características semelhantes às aquisições bem-sucedidas do passado.

---

## Processo de Análise - 3 Passos

### 📋 **Passo 1: Organização e Limpeza dos Dados**
**Script:** `data_cleaner.py`

**O que faz:**
Nesta etapa inicial, organizamos todas as informações das empresas que temos disponível. É como preparar documentos bagunçados para análise:

- **Padronização**: Uniformiza nomes de colunas, remove acentos e caractérios especiais
- **Identificação**: Marca claramente quais são as 2 empresas já adquiridas 
- **Conversão de dados**: Transforma informações em formatos comparáveis (ex: "sim/não" vira 1/0)
- **Limpeza de números**: Converte valores monetários, percentuais e métricas para formato numérico
- **Remoção de informações textuais**: Remove campos muito descritivos que não ajudam na comparação quantitativa

**Resultado:** Um arquivo limpo e padronizado (`dataset_clean_step1.csv`) pronto para análise.

---

### 🔧 **Passo 2: Preparação para Comparação**
**Script:** `matrix_generator.py`

**O que faz:**
Prepara os dados para que possamos comparar "maçãs com maçãs". É como converter diferentes moedas para uma moeda comum antes de comparar preços:

- **Preenchimento de lacunas**: Quando falta alguma informação sobre uma empresa, preenchemos com valores médios ou mais comuns
- **Padronização de escalas**: Coloca todas as métricas na mesma escala (uma empresa com receita de milhões não deve ser comparada diretamente com outra que tem receita em milhares)
- **Conversão de categorias**: Transforma características não-numéricas (como "tipo de produto" ou "localização") em números que possam ser comparados
- **Organização final**: Cria uma matriz com todas as características prontas para análise

**Resultado:** Uma base de dados totalmente processada (`dataset_model_ready_step2.csv`) e uma lista de todas as características analisadas (`feature_list_step2.csv`).

---

### 📊 **Passo 3: Análise de Similaridade e Ranking**
**Script:** `similiarity_analysis.py`

**O que faz:**
Compara cada empresa candidata com as empresas já adquiridas e cria um ranking. É como encontrar qual candidato a emprego tem o perfil mais parecido com os melhores funcionários da empresa:

- **Cálculo de similaridade**: Para cada candidata, calcula o quão parecida ela é com cada uma das empresas adquiridas
- **Geração de scores**: Cria pontuações de similaridade (média, máxima e mínima)
- **Criação de ranking**: Ordena as empresas candidatas da mais similar à menos similar às aquisições de sucesso
- **Normalização de scores**: Converte as pontuações para uma escala de 0 a 100 para facilitar a interpretação

**Resultado:** 
- `ranking_acquisition_similarity_step3.csv` - Ranking final das empresas candidatas com seus scores
- `candidate_vs_acquired_similarity_matrix.csv` - Matriz detalhada mostrando a similaridade de cada candidata com cada empresa adquirida

---

## Como Interpretar os Resultados

O arquivo final `ranking_acquisition_similarity_step3.csv` contém:

- **rank**: Posição da empresa no ranking (1 = mais similar)
- **empresa**: Nome da empresa candidata
- **similarity_mean**: Similaridade média com as empresas adquiridas
- **similarity_max**: Maior similaridade encontrada
- **similarity_min**: Menor similaridade encontrada
- **acquisition_score**: Score final de aquisição
- **acquisition_score_0_100**: Score normalizado de 0 a 100 (quanto maior, melhor)

**Interpretação prática:** 
As empresas no topo do ranking apresentam características mais similares às empresas que foram adquiridas com sucesso, sendo portanto candidatas prioritárias para novas aquisições.

---

## Estrutura de Arquivos

```
suzano_case/
├── scripts/
│   ├── data_cleaner.py           # Passo 1
│   ├── matrix_generator.py        # Passo 2
│   └── similiarity_analysis.py   # Passo 3
├── datasets/
│   ├── companies_features_with_new_companies.csv  # Dados originais
│   ├── dataset_clean_step1.csv                    # Após Passo 1
│   ├── dataset_model_ready_step2.csv              # Após Passo 2
│   ├── feature_list_step2.csv                     # Lista de características
│   ├── ranking_acquisition_similarity_step3.csv   # RESULTADO FINAL
│   └── candidate_vs_acquired_similarity_matrix.csv # Matriz de similaridade
└── README.md
```

---

## Executando a Análise

Para executar a análise completa, rode os scripts em sequência:

```bash
# Passo 1: Limpeza dos dados
python scripts/data_cleaner.py

# Passo 2: Preparação da matriz
python scripts/matrix_generator.py

# Passo 3: Análise de similaridade
python scripts/similiarity_analysis.py
```

Cada script gera os arquivos necessários para o próximo passo.