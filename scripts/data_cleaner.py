import pandas as pd
import numpy as np
import re

# =========================
# 1. CARREGAR BASE
# =========================
df = pd.read_csv("datasets/companies_features_with_new_companies.csv")

print("Shape original:", df.shape)
print(df.head())


# =========================
# 2. PADRONIZAR NOMES DAS COLUNAS
# =========================
def clean_column_name(col):
    col = str(col).strip().lower()
    col = col.replace("\n", "_")
    col = col.replace("%", "pct")
    col = col.replace("/", "_")
    col = col.replace(".", "")
    col = col.replace("-", "_")
    col = col.replace("(", "")
    col = col.replace(")", "")
    col = col.replace("?", "")
    col = col.replace("º", "num")
    col = col.replace("ã", "a").replace("á", "a").replace("à", "a")
    col = col.replace("é", "e").replace("ê", "e")
    col = col.replace("í", "i")
    col = col.replace("ó", "o").replace("ô", "o")
    col = col.replace("ú", "u")
    col = col.replace("ç", "c")
    col = re.sub(r"[^a-z0-9_]", "_", col)
    col = re.sub(r"_+", "_", col)
    col = col.strip("_")
    return col

df.columns = [clean_column_name(c) for c in df.columns]

print("\nColunas padronizadas:")
print(df.columns.tolist())


# =========================
# 3. IDENTIFICAR COLUNA DA EMPRESA
# =========================
# Ajuste aqui se o nome final da coluna for diferente
company_col = "empresa"
id_col = "id"

if company_col not in df.columns:
    raise ValueError(f"Coluna '{company_col}' não encontrada. Verifique o nome após limpeza.")

if id_col not in df.columns:
    raise ValueError(f"Coluna '{id_col}' não encontrada. Verifique o nome após limpeza.")


# =========================
# 4. MARCAR AS 2 EMPRESAS ADQUIRIDAS
# =========================
acquired_companies = [
    "Waynesville Extrusion (NC)",
    "Pine Bluff Mill (AR)"
]

# comparação mais robusta
df["target_acquired"] = df[company_col].astype(str).str.strip().str.lower().isin(
    [x.strip().lower() for x in acquired_companies]
).astype(int)

print("\nDistribuição target:")
print(df["target_acquired"].value_counts(dropna=False))


# =========================
# 5. CONVERTER CAMPOS BINÁRIOS
# =========================
binary_map = {
    "sim": 1,
    "nao": 0,
    "não": 0,
    "yes": 1,
    "no": 0,
    "y": 1,
    "n": 0,
    "true": 1,
    "false": 0
}

def map_binary_values(x):
    if pd.isna(x):
        return np.nan
    x = str(x).strip().lower()
    return binary_map.get(x, x)

for col in df.columns:
    df[col] = df[col].apply(map_binary_values)


# =========================
# 6. FUNÇÃO PARA CONVERTER TEXTO EM NÚMERO
# =========================
def parse_numeric(x):
    if pd.isna(x):
        return np.nan

    if isinstance(x, (int, float, np.number)):
        return x

    x = str(x).strip()

    if x == "":
        return np.nan

    # remove textos comuns
    x = x.replace("US$MM", "")
    x = x.replace("US$", "")
    x = x.replace("km", "")
    x = x.replace("k ton", "")
    x = x.replace("%", "")
    x = x.replace(",", ".")
    x = x.replace(" ", "")

    # mantém apenas números, ponto e sinal
    x = re.sub(r"[^0-9\.\-]", "", x)

    if x in ["", "-", ".", "-."]:
        return np.nan

    try:
        return float(x)
    except:
        return np.nan


# =========================
# 7. TENTAR CONVERTER COLUNAS PROVAVELMENTE NUMÉRICAS
# =========================
# Você pode expandir essa lista depois
candidate_numeric_cols = [
    col for col in df.columns
    if any(token in col for token in [
        "ev", "receita", "ebitda", "margem", "capex", "div", "alavancagem",
        "cap", "utiliz", "dist", "score", "pct", "ano"
    ])
]

for col in candidate_numeric_cols:
    df[col] = df[col].apply(parse_numeric)

print("\nColunas numéricas candidatas:")
print(candidate_numeric_cols)


# =========================
# 8. REMOVER COLUNAS MUITO TEXTUAIS
# =========================
# Essas colunas costumam atrapalhar no começo
text_heavy_patterns = [
    "rationale",
    "risco",
    "comentario",
    "comentarios",
    "notas",
    "origem_fornecedores",
    "logistica",
    "principais_estados",
    "produtos_fabricados",
    "certificacoes",
    "certificacoes_normas",
    "gatilho_de_venda",
    "proprietario",
    "ticket",
    "hub_logistico_chave",
    "concentracao_manufatura"
]

drop_cols = []
for col in df.columns:
    if any(pattern in col for pattern in text_heavy_patterns):
        drop_cols.append(col)

# Nunca remover ID, nome e target aqui
drop_cols = [c for c in drop_cols if c not in [id_col, company_col, "target_acquired"]]

df_model = df.drop(columns=drop_cols).copy()

print("\nColunas removidas:")
print(drop_cols)

print("\nShape após limpeza inicial:", df_model.shape)


# =========================
# 9. CHECAR TIPOS
# =========================
print("\nTipos das colunas:")
print(df_model.dtypes.sort_index())


# =========================
# 10. SALVAR BASE LIMPA
# =========================
df_model.to_csv("dataset_clean_step1.csv", index=False)

print("\nArquivo salvo: dataset_clean_step1.csv")
print(df_model.head())