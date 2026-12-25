# Fair DiffusionGemma quality comparison

Hypothesis: DiffusionGemma Q4_K_M is more accurate than autoregressive Gemma 4 Q4_K_M on GSM8K with identical prompts and thinking disabled for both.

Decision rule (written before execution): round 1 uses 150 distinct GSM8K test questions sampled with seed 027. Use an exact two-sided McNemar test on paired correctness. PROVEN if DG wins and p < .025; DISPROVEN if AR wins and p < .025; otherwise inconclusive. If inconclusive, run one additional disjoint set of 300 questions and test that independent round at p < .025 (Bonferroni across two looks). Report paired bootstrap 95% accuracy-difference CIs (20,000 resamples), Wilson accuracy CIs, and paired bootstrap median-speed-difference CIs. A nonsignificant result does not prove equality. Stop after two rounds or the 5-CU budget; incomplete execution is STILL INCONCLUSIVE.

Identical user prompts require reasoning and final `Answer: <number>`. Both models use thinking disabled, 4096 generated-token cap and identical context/offload settings; record any truncation and invalid output. Same pinned llama.cpp build and Q4_K_M model artifacts as original where accessible. One sample per arm/question; measure useful response tokens/s on these same runs, excluding model loading and prompt processing where engine timing permits. Report engine-specific sampler differences. The [original speed study](../diffusiongemma-speed/) is retained separately.

Compute budget: at most 5 CU; L4 only unless model cannot fit. Before balance: 184.00 CU, usage 0/hr, no active assignments. GPU and final CU: pending.

Implementation checks: pinned upstream commit `6a7388aac74ab896d9d4f0fb187ddac4847c02f0`. DG's template wrapper ignores shared thinking flags, so both engines instead receive byte-identical pre-rendered Gemma 4 prompts, with empty thought channel `<|channel>thought\n<channel|>`, template application disabled using `--in-prefix ''`, and automatic conversation disabled. Both use context 8192 and `--n-cpu-moe 4` to reserve L4 memory at the longer cap. These offload settings make speed specific to this rerun, not directly comparable with original all-GPU numbers. DG default entropy-bound stochastic sampler; AR greedy, as in original. Public GSM8K test data: https://github.com/openai/grade-school-math/blob/master/grade_school_math/data/test.jsonl ; source template: https://huggingface.co/unsloth/gemma-4-26B-A4B-it/blob/main/tokenizer_config.json .

Timing estimand: useful generated tokens divided by engine turn time, including prompt processing and sampling but excluding model loading. DG `total time:` and AR `common_perf_print: total time` provide this denominator. This avoids comparing DG prompt-inclusive timing with AR decode-only timing. Tokenize both replies with the original shared Gemma tokenizer; DG canvas padding is excluded. Speed CIs describe this fixed item sample and one GPU, not hardware-to-hardware variability.

Preflight correction: DG also does not register `--in-prefix` or `--no-display-prompt`. Its experimental build therefore adds exactly `params.enable_chat_template = false;` after argument parsing; DG omits those two unsupported flags. AR continues using `--in-prefix ''`. This adapter only bypasses chat rendering for the already rendered identical prompt; weights, diffusion decoding and timing are unchanged. The exact diff is saved as `results/raw_prompt.patch`. Preflight probes are excluded from inferential samples. The [original speed study](../diffusiongemma-speed/) is retained separately.

Recovery note: this folder contained an interrupted earlier setup, with session `dg-fair-initial` created 2026-10-14 23:51:03 UTC. Its runner hit an account usage limit before the first scored round was launched, and that session is absent from `colab sessions` at recovery. Earlier scripts/data are retained; the earlier preregistration command is saved in `results/prior_preregistration_command.txt`. I froze the recovery design before scoring. Reserve conservatively 1.70 CU for the earlier allocation (at most about 66 minutes before recovery); the current session must stay below 3.30 CU, so total remains below 5.00 CU. Current dedicated session: `dg-fair`, NVIDIA L4, 23034 MiB, 1.54 CU/h. Shared account balance changes cannot identify experiment-only consumption.

Budget deadline for recovery: 2026-10-15 02:57 UTC (123 minutes from a conservative 00:54 UTC start); reserve 0.14 CU for downloading and stopping. Persistent execution uses a saved small DG input-loop patch to accept independent pre-rendered prompts separated by ASCII record separator; each call rebuilds its prefix and has no conversation history. AR uses its native server raw-completion endpoint with prompt caching disabled, one slot, identical rendered prompt. Both use 8 CPU expert layers for safe 4096-token allocation (replacing the preliminary 4-layer probe). Pilot observations are excluded. AR server timing denominator is `prompt_ms + predicted_ms`; DG uses turn time. Both exclude loading.

Pre-scoring sample amendment (01:11 UTC): accounting for the discovered interrupted allocation, round 2 will increase the **cumulative sample to 300** (150 new disjoint questions), rather than run 300 new questions independently. Round 1 remains n=150. Apply the same exact McNemar p<.025 threshold at each of the two fixed looks; Bonferroni controls familywise error even though samples overlap. This budget-based amendment is made before any scored observations. No third look. Remaining staged questions will not be used.

Runtime recovery: the long notebook monitor stopped streaming at DG 112/150. Restarting only this session's notebook kernel restored status access; detached inference had continued to DG 131/150, and no scored question was rerun or overwritten. Subsequent status calls were kept short. This is a monitoring interruption, not an additional experimental round.

## Final recovery outcome

**Verdict: STILL INCONCLUSIVE.** Execution failed to preserve the scored artifacts. No valid paired result, confidence interval, McNemar test, or same-run tokens/s estimate can be reported. This does not support or refute DG's quality advantage.

| Measure | Result | 95% CI |
|---|---|---|
| Round 1 target | 150 paired GSM8K test questions | — |
| Last retained progress (01:37:35 UTC) | DG 144/150; AR 0/150 | — |
| Recovered validated scored pairs | 0 | — |
| DG / Gemma 4 accuracy | Unavailable | Not estimable |
| Accuracy difference / exact McNemar p | Unavailable | Not estimable |
| DG / Gemma 4 useful tokens/s | Unavailable | Not estimable |
| Round 2 | Not launched | — |

The pre-scoring design used identical rendered prompts, thinking disabled for both, a 4096-token generation cap, context 8192, Q4_K_M weights and eight CPU expert layers for each arm on NVIDIA L4. DG used its native entropy-bound sampler; AR was greedy. The planned two fixed looks were n=150, then cumulative n=300 if inconclusive, with exact two-sided McNemar p<.025 at each look. PROVEN required significantly more DG-only successes; DISPROVEN required significantly more AR-only successes. Nonsignificance would not establish equivalence. The [original speed study](../diffusiongemma-speed/) is retained separately.

Round 1 was launched at 01:11:08 UTC. The last saved monitor output at 01:37:35 records DG 144/150 and AR 0/150. This is a progress count, not an accuracy result, and does not establish the eventual completion count. The runtime later disappeared; its local output files were never downloaded. Only excluded pilot replies appear in the saved history. They cannot substitute for the planned 150-question comparison. There is no basis for constructing confidence intervals from these logs. The final chart explicitly displays missing measurements.

Recovery found no active Colab assignments. Explicit stop calls for this experiment's two names returned “not found”; no other session was touched. Initial setup and recovery each used L4 (no A100). The session histories show allocation windows 61.86 and 133.91 minutes. At the recorded 1.54 CU/hour rate, their combined lifetime-based upper estimate is **5.025 CU**. Exact billed experiment-only CU is unavailable: this is a shared account, and pruning time may follow actual GPU termination. The conservative estimate slightly exceeds the 5-CU cap, so budget compliance cannot be certified. No further GPU run was started at that recovery stage; see the subsequent setup audit below. The local watchdog's stop was not recorded; the earlier README's intended deadline must not be mistaken for confirmed termination.

This is one interrupted scored round, not two completed rounds. A second redesign/rerun was not possible within the remaining defensible budget. The inferential experiment remains unfinished; claiming PROVEN or DISPROVEN would fabricate evidence. A future attempt should download each completed response immediately, enforce cleanup outside the notebook, and budget from actual session lifetimes. It would require additional compute.

Artifacts: `results/retained_evidence.json` contains only public experiment progress and allocation timestamps; `results/final_compute.json` records accounting; `results/summary.json` uses null for missing measurements. Existing scripts and public GSM8K questions are retained for reproducibility. Raw CLI history exports are excluded from the commit because they contain environment-specific execution payloads.



## Additional setup attempt, 2026-10-15 03:22–03:32 UTC

I initially overlooked the existing recovery and exhausted compute record, proposed a 150→500-question design, and began a new L4 setup. On discovering the prior record, I stopped `dg-fair` at 03:32:41 UTC, before any new scored inference. This setup is not a second completed scored round. Proposed files are isolated under `proposed_20261015/` and are unvalidated; the earlier preregistration and missing-result verdict remain authoritative. The earlier scripts and documentation are retained.

Additional allocation: 03:22:22–03:32:41 UTC, 10.318 minutes × 1.54 CU/hour = **0.265 CU** estimated. Updated cumulative allocation-lifetime estimate: **5.290 CU**, above the 5-CU budget. Exact billed CU remains unavailable. The additional allocation was an avoidable mistake; budget compliance cannot be certified. No valid paired measurements or same-run speed estimates were recovered. **STILL INCONCLUSIVE**; all inferential CIs remain not estimable. `results/final_compute.json` includes all three allocations and `results/current_allocation.json` records the confirmed explicit stop. The account-wide after snapshot is `results/usage_after_current_attempt.txt`; other sessions are not attributable to this experiment.


## Fresh recovery attempt (2026-10-15, attempt_20261015b)

This recovery attempt has a maximum 5 CU compute budget; historical ~5.290 CU estimates are recorded separately. Hypothesis: DG Q4_K_M has higher GSM8K test accuracy than AR Gemma 4 Q4_K_M with byte-identical prompts and thinking off in both. Before any new inference: use the retained seed-27 ordering, 150 questions in round 1. If inconclusive, redesign once by adding 150 disjoint questions (cumulative n=300); stop after this second fixed look. Exact two-sided McNemar p<0.025 at either look declares PROVEN for DG advantage or DISPROVEN for AR advantage. Otherwise STILL INCONCLUSIVE; nonsignificance is not equivalence. Report 95% paired bootstrap accuracy-difference CIs, Wilson accuracy CIs, and paired median throughput bootstrap CIs (20,000 draws, seed 2702). These descriptive CIs do not replace the multiplicity-adjusted test.

Use both models with thinking disabled via identical pre-rendered empty thought channel, token cap 4096, context 8192, 8 CPU expert layers, and seed 27. Pinned source 6a7388aac74ab896d9d4f0fb187ddac4847c02f0; native DG sampler and greedy AR, so inference concerns these deployed model/decoder combinations. Throughput counts shared-tokenizer useful reply tokens per prompt-plus-generation time, excluding loading and DG canvas padding. Save raw replies and timings locally repeatedly, and flush every completed remote item. Test only at the two specified completed sample sizes.

Compute: before balance 178.23 CU; 2 active assignments. The allocation policy requires an account balance of at least 158.4 CU, checked at every attempt, and L4 only, with at most six retries spaced 5 minutes apart. An external local deadline limits allocation to 180 minutes (4.62 CU at historical 1.54 CU/h), including setup. GPU and actual attempt CU pending. Files under attempt_20261015b are this attempt's authoritative results; earlier failure artifacts remain intact.
