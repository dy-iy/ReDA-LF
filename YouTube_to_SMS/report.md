# YouTube -> SMS 标注脚本泛化性分析报告

- **源域脚本**：`YouTube v5`（`../benchmark/YouTube/versions/v5/lfs.py`）
- **目标域数据**：`SMS` 固定划分（`data/SMS/`）
- **目标域原域参照**：`SMS v8`（`../benchmark/SMS/versions/v8`）

## 1. 主对比表（对齐论文 5.2.4 节）

| 聚合方式 | 脚本来源 | 测试集 LF 覆盖率 | 输出覆盖率 / 冲突率 | 弱标签 Full F1 / Acc | 已覆盖 Acc | TF-IDF+LR（Macro-F1 / Acc） | BERT（Macro-F1 / Acc） |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| MV (simple_vote) | YouTube v5 直接迁移 | 11.40% | 11.40% / 0.00% | 20.09% / 10.80% | 94.74% | 78.11% / 92.40% | — |
| MV (simple_vote) | SMS v8 原域参照 | 83.20% | 83.00% / 1.20% | 88.64% / 81.80% | 98.55% | 96.37% / 98.40% | — |
| MV (simple_vote) | **差值 Δ（迁移 − 原域）** | -71.80 pp | -71.60 pp / -1.20 pp | -68.55 pp / -71.00 pp | -3.82 pp | -18.26 pp / -6.00 pp | — / — |
| Snorkel | YouTube v5 直接迁移 | 11.40% | 11.40% / 0.00% | 9.59% / 9.40% | 82.46% | 46.41% / 86.60% | — |
| Snorkel | SMS v8 原域参照 | 83.20% | 83.20% / 1.20% | 87.52% / 81.40% | 97.84% | 94.90% / 97.80% | — |
| Snorkel | **差值 Δ（迁移 − 原域）** | -71.80 pp | -71.80 pp / -1.20 pp | -77.93 pp / -72.00 pp | -15.38 pp | -48.49 pp / -11.20 pp | — / — |

## 2. 单条源域 LF 跨领域迁移诊断

共 20 条源域 LF：休眠未触发：8 条；有效迁移：5 条；低频或中等迁移：7 条。

| LF | 目标倾向 | 源域验证准确率 | 源域训练覆盖 | 目标训练覆盖 | 目标测试投票数 | 目标测试准确率 | 目标训练冲突率 | 迁移状态 |
| :--- | :---: | ---: | ---: | ---: | ---: | ---: | ---: | :---: |
| `lf_short_positive_praise_ham` | ham | 100.00% | 16.07% | 8.07% | 30 | 93.33% | 0.00% | 有效迁移 |
| `lf_short_appreciation_ham` | ham | 100.00% | 15.42% | 4.88% | 20 | 100.00% | 0.00% | 有效迁移 |
| `lf_song_emotion_lexicon_ham` | ham | 100.00% | 1.30% | 2.49% | 9 | 100.00% | 0.00% | 有效迁移 |
| `lf_promotional_link` | spam | 100.00% | 4.03% | 0.68% | 5 | 100.00% | 0.00% | 有效迁移 |
| `lf_money_offer` | spam | 100.00% | 1.84% | 0.57% | 4 | 75.00% | 0.00% | 低频或中等迁移 |
| `lf_personal_reaction` | ham | 100.00% | 0.59% | 0.57% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_urgency_social_proof_promo` | spam | 100.00% | 0.42% | 0.15% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_video_opinion` | ham | 100.00% | 8.24% | 0.09% | 1 | 100.00% | 0.00% | 有效迁移 |
| `lf_emotional_impact_ham` | ham | 100.00% | 0.24% | 0.07% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_nostalgia_time_reflection_ham` | ham | 75.00% | 2.19% | 0.07% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_multilingual_promo_cta` | spam | 100.00% | 0.24% | 0.02% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_search_directive_promo` | spam | 100.00% | 1.30% | 0.02% | 0 | — | 0.00% | 低频或中等迁移 |
| `lf_self_promotion` | none | 100.00% | 11.21% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_view_discussion` | none | 100.00% | 3.50% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_checkout_share_promo` | none | 100.00% | 15.78% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_reciprocal_engagement_spam` | none | 100.00% | 6.76% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_comment_bait_spam` | none | 100.00% | 1.60% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_engagement_cluster_no_opinion` | none | 100.00% | 4.39% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_negative_song_reaction_ham` | none | 100.00% | 0.53% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
| `lf_checkout_possessive_content` | none | 100.00% | 14.47% | 0.00% | 0 | — | 0.00% | 休眠未触发 |
