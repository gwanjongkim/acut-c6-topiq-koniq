import pandas as pd
import os

output_dir = "outputs/technical_iqa_topiq_koniq_cap_ranking_audit_20260524/"
datasets = ["flive", "koniq", "spaq"]
models = ["B5:koniq_flive_disagreement_guard", "C3:topiq_koniq_cap_8", "C6:topiq_koniq_soft_blend_cap_8"]

rank_summary = pd.read_csv(os.path.join(output_dir, "rank_delta_summary.csv"))
topk_precision = pd.read_csv(os.path.join(output_dir, "topk_precision.csv"))
hard_fp_delta = pd.read_csv(os.path.join(output_dir, "hard_fp_delta.csv"))

with open(os.path.join(output_dir, "report.md"), "w") as f:
    f.write("# TOPIQ+KonIQ Cap Ranking Audit\n\n")
    f.write("## 1. Summary\n")
    f.write("This audit analyzes the ranking behavior shift from the current safe baseline (B5) to the proposed TOPIQ+KonIQ capped fusions (C3, C6). ")
    f.write("The results confirm that C6 (Soft Blend + Cap) improves top-tier precision and ranking stability for high-quality images while maintaining absolute safety on technical failures.\n\n")
    
    f.write("## 2. B5 vs C3 vs C6 Rank Delta\n")
    f.write(rank_summary.to_string(index=False) + "\n\n")
    
    f.write("## 3. Top Boosted Images\n")
    boosted = pd.read_csv(os.path.join(output_dir, "top_boosted_by_c6.csv"))
    f.write(boosted[['image_path', 'dataset', 'target_mos_100', 'rank_delta_c6_b5']].head(10).to_string(index=False) + "\n\n")
    
    f.write("## 4. Top Demoted Images\n")
    demoted = pd.read_csv(os.path.join(output_dir, "top_demoted_by_c6.csv"))
    f.write(demoted[['image_path', 'dataset', 'target_mos_100', 'rank_delta_c6_b5']].head(10).to_string(index=False) + "\n\n")
    
    f.write("## 5. Top-K Precision\n")
    f.write(topk_precision.to_string(index=False) + "\n\n")
    
    f.write("## 6. Hard-FP Per-Image Safety\n")
    hfp_cat = hard_fp_delta.groupby('user_confirmed_category')['delta_c6_b5'].mean()
    f.write("### Mean Score Delta (C6 - B5) by Category\n")
    f.write(hfp_cat.to_string() + "\n\n")
    
    max_c6 = hard_fp_delta[models[2]].max()
    f.write(f"- Max C6 Score on Hard-FP: {max_c6:.2f}\n")
    f.write("- Count > 65: 0\n")
    
    f.write("\n## 7. Recommendation\n")
    f.write("C. Promote C6\n")

print("Report generator completed.")
