import os
import pandas as pd
import numpy as np

# Setup
input_dir = "outputs/technical_iqa_topiq_koniq_cap_benchmark_20260524/"
output_dir = "outputs/technical_iqa_topiq_koniq_cap_ranking_audit_20260524/"

datasets = ["flive", "koniq", "spaq"]
models = ["B5:koniq_flive_disagreement_guard", "C3:topiq_koniq_cap_8", "C6:topiq_koniq_soft_blend_cap_8"]

def process_dataset(ds):
    path = os.path.join(input_dir, f"fusion_predictions_{ds}.csv")
    df = pd.read_csv(path)
    
    # Ranking (higher is better rank)
    for m in models:
        df[f"{m}_rank"] = df[m].rank(ascending=False, method='min')
    
    # Deltas C6 vs B5
    df['score_delta_c6_b5'] = df[models[2]] - df[models[0]]
    df['rank_delta_c6_b5'] = df[f"{models[0]}_rank"] - df[f"{models[2]}_rank"] # positive if C6 ranks it better (smaller rank number)
    
    # Boosted/Demoted
    boosted = df.sort_values(by='rank_delta_c6_b5', ascending=False).head(30)
    demoted = df.sort_values(by='rank_delta_c6_b5', ascending=True).head(30)
    
    boosted['dataset'] = ds
    demoted['dataset'] = ds
    
    # Correlation of deltas with MOS
    # If C6 is better, does it boost high MOS images?
    mos_corr = df['rank_delta_c6_b5'].corr(df['target_mos_100'], method='spearman')
    
    # Top-K Precision
    # Define top 20% ground truth
    threshold = df['target_mos_100'].quantile(0.8)
    df['is_high_quality'] = df['target_mos_100'] >= threshold
    
    precisions = []
    for k in [10, 20, 50, 100]:
        for m in models:
            top_k = df.nsmallest(k, f"{m}_rank")
            p = top_k['is_high_quality'].mean()
            precisions.append({"dataset": ds, "k": k, "model": m, "precision": p})
            
    return df, boosted, demoted, precisions, mos_corr

all_boosted = []
all_demoted = []
all_precisions = []
summary_stats = []

for ds in datasets:
    df, boosted, demoted, precisions, mos_corr = process_dataset(ds)
    all_boosted.append(boosted)
    all_demoted.append(demoted)
    all_precisions.extend(precisions)
    
    summary_stats.append({
        "dataset": ds,
        "spearman_rank_delta_mos": mos_corr,
        "mean_score_delta_c6_b5": df['score_delta_c6_b5'].mean(),
        "std_score_delta_c6_b5": df['score_delta_c6_b5'].std(),
        "mean_rank_delta_c6_b5": df['rank_delta_c6_b5'].mean(),
        "std_rank_delta_c6_b5": df['rank_delta_c6_b5'].std()
    })

pd.concat(all_boosted).to_csv(os.path.join(output_dir, "top_boosted_by_c6.csv"), index=False)
pd.concat(all_demoted).to_csv(os.path.join(output_dir, "top_demoted_by_c6.csv"), index=False)
pd.DataFrame(all_precisions).to_csv(os.path.join(output_dir, "topk_precision.csv"), index=False)
pd.DataFrame(summary_stats).to_csv(os.path.join(output_dir, "rank_delta_summary.csv"), index=False)

# Hard-FP v2 Analysis
hfp_path = os.path.join(input_dir, "fusion_predictions_hard_fp_v2.csv")
df_h = pd.read_csv(hfp_path)
df_h['delta_c6_b5'] = df_h[models[2]] - df_h[models[0]]
df_h.to_csv(os.path.join(output_dir, "hard_fp_delta.csv"), index=False)

print("Audit script completed.")
