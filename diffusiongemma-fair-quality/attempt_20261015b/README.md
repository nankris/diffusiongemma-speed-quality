# Fair-quality recovery preregistration


## Fresh recovery attempt (2026-10-15, attempt_20261015b)

This recovery attempt has a maximum 5 CU compute budget; historical ~5.290 CU estimates are recorded separately. Hypothesis: DG Q4_K_M has higher GSM8K test accuracy than AR Gemma 4 Q4_K_M with byte-identical prompts and thinking off in both. Before any new inference: use the retained seed-27 ordering, 150 questions in round 1. If inconclusive, redesign once by adding 150 disjoint questions (cumulative n=300); stop after this second fixed look. Exact two-sided McNemar p<0.025 at either look declares PROVEN for DG advantage or DISPROVEN for AR advantage. Otherwise STILL INCONCLUSIVE; nonsignificance is not equivalence. Report 95% paired bootstrap accuracy-difference CIs, Wilson accuracy CIs, and paired median throughput bootstrap CIs (20,000 draws, seed 2702). These descriptive CIs do not replace the multiplicity-adjusted test.

Use both models with thinking disabled via identical pre-rendered empty thought channel, token cap 4096, context 8192, 8 CPU expert layers, and seed 27. Pinned source 6a7388aac74ab896d9d4f0fb187ddac4847c02f0; native DG sampler and greedy AR, so inference concerns these deployed model/decoder combinations. Throughput counts shared-tokenizer useful reply tokens per prompt-plus-generation time, excluding loading and DG canvas padding. Save raw replies and timings locally repeatedly, and flush every completed remote item. Test only at the two specified completed sample sizes.

Compute: before balance 178.23 CU; 2 active assignments. The allocation policy requires an account balance of at least 158.4 CU, checked at every attempt, and L4 only, with at most six retries spaced 5 minutes apart. An external local deadline limits allocation to 180 minutes (4.62 CU at historical 1.54 CU/h), including setup. GPU and actual attempt CU pending. Files under attempt_20261015b are this attempt's authoritative results; earlier failure artifacts remain intact.
