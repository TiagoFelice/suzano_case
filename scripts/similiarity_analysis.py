import pandas as pd
import numpy as np

from sklearn.metrics.pairwise import cosine_similarity

# =====================================
# 1. CARREGAR BASE PRONTA DO STEP 2
# =====================================
df = pd.read_csv("datasets/dataset_model_ready_step2.csv")

id_col = "id"
company_col = "empresa"
target_col = "target_acquired"

required_cols = [id_col, company_col, target_col]
for col in required_cols:
    if col not in df.columns:
        raise ValueError(f"Coluna obrigatória não encontrada: {col}")

print("Shape da base:", df.shape)
print(df[[id_col, company_col, target_col]].head())


# =====================================
# 2. SEPARAR FEATURES
# =====================================
feature_cols = [c for c in df.columns if c not in [id_col, company_col, target_col]]

X = df[feature_cols].copy()

# segurança: garantir tudo numérico
X = X.apply(pd.to_numeric, errors="coerce").fillna(0)


# =====================================
# 3. SEPARAR ADQUIRIDAS VS CANDIDATAS
# =====================================
acquired_df = df[df[target_col] == 1].copy()
candidate_df = df[df[target_col] == 0].copy()

if acquired_df.shape[0] < 1:
    raise ValueError("Nenhuma empresa adquirida encontrada em target_acquired.")

if candidate_df.shape[0] < 1:
    raise ValueError("Nenhuma empresa candidata encontrada.")

X_acquired = acquired_df[feature_cols].apply(pd.to_numeric, errors="coerce").fillna(0)
X_candidates = candidate_df[feature_cols].apply(pd.to_numeric, errors="coerce").fillna(0)

print("\nQtd adquiridas:", acquired_df.shape[0])
print("Qtd candidatas:", candidate_df.shape[0])


# =====================================
# 4. CALCULAR COSINE SIMILARITY
# =====================================
# matriz: (num_candidatas x num_adquiridas)
sim_matrix = cosine_similarity(X_candidates, X_acquired)

sim_df = pd.DataFrame(
    sim_matrix,
    index=candidate_df[company_col].values,
    columns=acquired_df[company_col].values
)

print("\nMatriz de similaridade:")
print(sim_df.head())


# =====================================
# 5. CRIAR SCORE FINAL
# =====================================
candidate_df = candidate_df.copy()

candidate_df["similarity_mean"] = sim_matrix.mean(axis=1)
candidate_df["similarity_max"] = sim_matrix.max(axis=1)
candidate_df["similarity_min"] = sim_matrix.min(axis=1)

# score final: você pode ajustar depois
candidate_df["acquisition_score"] = candidate_df["similarity_mean"]


# =====================================
# 6. RANKING FINAL
# =====================================
ranking = candidate_df[[id_col, company_col, "similarity_mean", "similarity_max", "similarity_min", "acquisition_score"]].copy()

ranking = ranking.sort_values("acquisition_score", ascending=False).reset_index(drop=True)
ranking["rank"] = np.arange(1, len(ranking) + 1)

ranking = ranking[["rank", id_col, company_col, "similarity_mean", "similarity_max", "similarity_min", "acquisition_score"]]

print("\nRanking final:")
print(ranking)


# =====================================
# 7. NORMALIZAR SCORE PARA 0-100
# =====================================
min_score = ranking["acquisition_score"].min()
max_score = ranking["acquisition_score"].max()

if max_score > min_score:
    ranking["acquisition_score_0_100"] = (
        (ranking["acquisition_score"] - min_score) / (max_score - min_score)
    ) * 100
else:
    ranking["acquisition_score_0_100"] = 100

ranking["acquisition_score_0_100"] = ranking["acquisition_score_0_100"].round(2)


# =====================================
# 8. SALVAR RESULTADOS
# =====================================
ranking.to_csv("ranking_acquisition_similarity_step3.csv", index=False)
sim_df.to_csv("candidate_vs_acquired_similarity_matrix.csv")

print("\nArquivos salvos:")
print("- ranking_acquisition_similarity_step3.csv")
print("- candidate_vs_acquired_similarity_matrix.csv")

print("\nTop 10 empresas mais parecidas com as adquiridas:")
print(ranking.head(10))