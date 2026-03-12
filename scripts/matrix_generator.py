import pandas as pd
import numpy as np

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

# =====================================
# 1. CARREGAR BASE LIMPA DO STEP 1
# =====================================
df = pd.read_csv("datasets/dataset_clean_step1.csv")

print("Shape da base:", df.shape)
print(df.head())


# =====================================
# 2. DEFINIR COLUNAS ESPECIAIS
# =====================================
id_col = "id"
company_col = "empresa"
target_col = "target_acquired"

required_cols = [id_col, company_col, target_col]
for col in required_cols:
    if col not in df.columns:
        raise ValueError(f"Coluna obrigatória não encontrada: {col}")


# =====================================
# 3. SEPARAR FEATURES E TARGET
# =====================================
X = df.drop(columns=[target_col])
y = df[target_col].copy()

print("\nDistribuição do target:")
print(y.value_counts(dropna=False))


# =====================================
# 4. IDENTIFICAR COLUNAS NUMÉRICAS E CATEGÓRICAS
# =====================================
feature_cols = [c for c in X.columns if c not in [id_col, company_col]]

numeric_cols = X[feature_cols].select_dtypes(include=[np.number]).columns.tolist()
categorical_cols = X[feature_cols].select_dtypes(include=["object", "category", "bool"]).columns.tolist()

print("\nColunas numéricas:")
print(numeric_cols)

print("\nColunas categóricas:")
print(categorical_cols)


# =====================================
# 5. PIPELINE PARA NUMÉRICAS
# =====================================
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])


# =====================================
# 6. PIPELINE PARA CATEGÓRICAS
# =====================================
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
])


# =====================================
# 7. COLUMN TRANSFORMER
# =====================================
preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_cols),
        ("cat", categorical_transformer, categorical_cols)
    ],
    remainder="drop"
)


# =====================================
# 8. APLICAR TRANSFORMAÇÕES
# =====================================
X_processed = preprocessor.fit_transform(X[feature_cols])

print("\nShape da matriz transformada:", X_processed.shape)


# =====================================
# 9. RECUPERAR NOMES DAS FEATURES
# =====================================
num_feature_names = numeric_cols

if len(categorical_cols) > 0:
    cat_feature_names = preprocessor.named_transformers_["cat"] \
        .named_steps["onehot"] \
        .get_feature_names_out(categorical_cols) \
        .tolist()
else:
    cat_feature_names = []

final_feature_names = num_feature_names + cat_feature_names

print("\nNúmero total de features finais:", len(final_feature_names))


# =====================================
# 10. TRANSFORMAR EM DATAFRAME
# =====================================
X_final = pd.DataFrame(X_processed, columns=final_feature_names, index=df.index)

# recolocar colunas de identificação
X_final.insert(0, company_col, df[company_col])
X_final.insert(0, id_col, df[id_col])
X_final[target_col] = y.values

print("\nPreview da base final:")
print(X_final.head())


# =====================================
# 11. SALVAR SAÍDAS
# =====================================
X_final.to_csv("dataset_model_ready_step2.csv", index=False)

feature_map = pd.DataFrame({
    "feature_name": final_feature_names
})
feature_map.to_csv("feature_list_step2.csv", index=False)

print("\nArquivos salvos:")
print("- dataset_model_ready_step2.csv")
print("- feature_list_step2.csv")