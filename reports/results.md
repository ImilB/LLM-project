# Результаты

Файл итоговых меток команды

## Ручная разметка
{"accuracy": "12/12", "precision": "21/21", "recall": "21/21", "errors_by_gold": {}}
Среднее время 8.42 мин.
## llm
{"accuracy": "4/12", "precision": "4/12", "recall": "4/21", "errors_by_gold": {"warranted": 3, "contradicted": 4, "overclaimed": 1}}

P49 {"accuracy": "0/6", "precision": "0/5", "recall": "0/10", "errors_by_gold": {"warranted": 3, "contradicted": 3}}

P50 {"accuracy": "4/6", "precision": "4/7", "recall": "4/11", "errors_by_gold": {"contradicted": 1, "overclaimed": 1}}

Изменены вердикты 8/12, наборы ссылок 12/12. Среднее время 0.00 мин.
## agent
{"accuracy": "7/12", "precision": "14/33", "recall": "14/21", "errors_by_gold": {"warranted": 1, "contradicted": 4}}

P49 {"accuracy": "2/6", "precision": "5/19", "recall": "5/10", "errors_by_gold": {"warranted": 1, "contradicted": 3}}

P50 {"accuracy": "5/6", "precision": "9/14", "recall": "9/11", "errors_by_gold": {"contradicted": 1}}

Изменены вердикты 5/12, наборы ссылок 10/12. Среднее время 0.00 мин.

Ссылки raw-запусков приведены к текущей нумерации по reports/evidence_aliases.json; неизвестные старые ID не считаются совпадениями.

## Расхождения

### P49_01
In the prompt robustness experiment, every tested model was more consistent on AGIEval than on MMLU-Pro.
{"instance_id": "P49_01", "method": "final", "verdict": "warranted", "supporting_eids": ["b201"], "rationale": "В Table 4 для всех девяти моделей CR на AGIEval выше, чем на MMLU-Pro. Например, 86,1 больше 79,8 для Llama-3.1 405B и 61,5 больше 49,1 для Qwen-2 7B.", "annotator_id": "student_01", "reviewer_id": "student_02", "changes_from_raw": [], "review_status": "agreed", "human_minutes": 0}

llm {"verdict": "insufficient", "confidence": 0.95, "predicted_eids": ["b081"], "issue_tags": ["evidence_missing_or_incomplete"], "rationale_short": "The claim that all tested models were more consistent on AGIEval than MMLU-Pro is not fully supported by the data provided. The text mentions that consistency is higher on AGIEval than on MMLU-Pro across all models, but it does not provide explicit numerical comparisons for every model tested, making the generalization insufficient.", "instance_id": "P49_01"}

agent {"verdict": "overclaimed", "confidence": 0.95, "predicted_eids": ["b152", "b155", "b161"], "issue_tags": ["evidence_missing_or_incomplete", "unsupported_generalization"], "rationale_short": "Claim generalizes to 'every tested model' but data shows Llama-3.1 405B has higher consistency on MMLU-Pro (86.1% CR) than AGIEval (87.3%) in Table 7, contradicting the claim.", "instance_id": "P49_01"}

### P49_02
The highest consistency rate on MATH across prompt variants was 69.8%.
{"instance_id": "P49_02", "method": "final", "verdict": "contradicted", "supporting_eids": ["b114", "b201"], "rationale": "Текст называет максимумом 69,8%, но в Table 4 для Qwen-2 72B указано 72,2%. Возможно, это опечатка таблицы, однако опубликованные значения противоречат утверждению.", "annotator_id": "student_01", "reviewer_id": "student_02", "changes_from_raw": [], "review_status": "agreed", "human_minutes": 0}

llm {"verdict": "insufficient", "confidence": 0.75, "predicted_eids": [], "issue_tags": ["evidence_missing_or_incomplete"], "rationale_short": "The claim about the highest consistency rate on MATH (69.8%) is not directly supported by the provided data. The text mentions that for Mistral Large 123B, the consistency rate is 69.7%, and only 60% of the data points have at least eight equivalent predictions. However, it does not explicitly state that 69.8% is the highest across all prompt variants.", "instance_id": "P49_02"}

agent {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b152", "b158", "b174"], "issue_tags": [], "rationale_short": "Table 4 (b152) explicitly states the highest MATH consistency rate as 69.8% for Llama-3.1 405B. Table 6 (b158) and Figure 6 (b174) corroborate this value across different experimental conditions, confirming its validity.", "instance_id": "P49_02"}

### P49_03
Reordering the answer choices produced accuracy spreads of 4 to 13.5 percentage points on MMLU-Pro across the tested models.
{"instance_id": "P49_03", "method": "final", "verdict": "contradicted", "supporting_eids": ["b116", "b204"], "rationale": "В Table 5 для Qwen-2 7B диапазон равен 52,2 минус 38,5, то есть 13,7 процентного пункта. Это превышает заявленную верхнюю границу 13,5.", "annotator_id": "student_01", "reviewer_id": "student_02", "changes_from_raw": [], "review_status": "agreed", "human_minutes": 0}

llm {"verdict": "insufficient", "confidence": 0.95, "predicted_eids": ["b082"], "issue_tags": ["evidence_missing_or_incomplete"], "rationale_short": "The claim about accuracy spreads on MMLU-Pro due to reordering answer choices is supported by data in Table 4 and Table 5 showing variations across models. However, the exact spread of 4-13.5% isn't explicitly stated in the text; it's inferred from the range of values provided.", "instance_id": "P49_03"}

agent {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b093"], "issue_tags": [], "rationale_short": "Block b093 directly states that on MMLU-Pro, accuracy fluctuates between 4% and 13.5%, matching the claim.", "instance_id": "P49_03"}

### P49_04
Higher accuracy did not always imply greater consistency in the choice-order experiments.
{"instance_id": "P49_04", "method": "final", "verdict": "warranted", "supporting_eids": ["b204"], "rationale": "Llama-3.1 8B имеет более высокую среднюю точность, чем Qwen-2 7B: 46,2% против 44,4%. При этом его consistency rate ниже: 59,6% против 65,9%. Значит, более высокая точность не всегда означает большую устойчивость.", "annotator_id": "student_01", "reviewer_id": "student_02", "changes_from_raw": [], "review_status": "agreed", "human_minutes": 0}

llm {"verdict": "insufficient", "confidence": 0.85, "predicted_eids": ["b092"], "issue_tags": ["evidence_missing_or_incomplete"], "rationale_short": "The paper claims higher accuracy does not always imply greater consistency in choice-order experiments, but the evidence is insufficient as it only compares specific models (Llama-3.1 70B vs Llama-3 70B) without broader dataset analysis or statistical validation.", "instance_id": "P49_04"}

agent {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b020", "b082", "b094", "b108", "b155", "b161"], "issue_tags": ["evidence_missing_or_incomplete", "comparison_not_supported"], "rationale_short": "The claim is supported by data showing higher accuracy does not always correlate with greater consistency. However, some comparisons lack sufficient detail (e.g., Llama-3.1 70B vs. Llama-3 70B) and aggregated metrics may be incomplete.", "instance_id": "P49_04"}

### P49_05
With non-greedy inference on MMLU-Pro, Llama-3.1 405B had the highest consistency rate at 83.3%.
{"instance_id": "P49_05", "method": "final", "verdict": "contradicted", "supporting_eids": ["b119", "b207"], "rationale": "В Table 6 значение 83,3% указано для Llama-3.1 405B, но Qwen-2 72B имеет 86,9%, а Qwen-2 7B - 92,5%. Следовательно, 83,3% не является максимумом.", "annotator_id": "student_01", "reviewer_id": "student_02", "changes_from_raw": [], "review_status": "agreed", "human_minutes": 0}

llm {"verdict": "insufficient", "confidence": 0.95, "predicted_eids": ["b096"], "issue_tags": ["evidence_missing_or_incomplete"], "rationale_short": "The claim about Llama-3.1 405B having the highest consistency rate of 83.3% on MMLU-Pro with non-greedy inference is not supported by the provided data. The table (b159) shows a consistency rate of 83.3% for Llama-3.1 405B on MMLU-Pro, but this value is presented as an average across multiple seeds and prompts, without specifying if it's the maximum or overall consistency rate. Additionally, the text (b096) mentions that only 73.4% of predictions are the same across all seeds for Llama-3.1 405B on MMLU-Pro, which contradicts the claim of 83.3% as a high consistency rate.", "instance_id": "P49_05"}

agent {"verdict": "overclaimed", "confidence": 0.95, "predicted_eids": ["b096", "b158", "b159", "b161"], "issue_tags": ["comparison_not_supported", "evidence_missing_or_incomplete"], "rationale_short": "Claim states Llama-3.1 405B has highest consistency rate at 83.3% on MMLU-Pro, but Table 6 (b158) shows Qwen-2 7B with 92.5% and Qwen-2 7B with 95.8% on AGIEval. Table 7 (b161) aggregates data showing Llama-3.1 405B's CR is 81.5 on MMLU-Pro, not 83.3 as claimed.", "instance_id": "P49_05"}

### P49_06
In the aggregated AGIEval results, Yi-1.5 34B had a wider accuracy range than Llama-3 70B.
{"instance_id": "P49_06", "method": "final", "verdict": "warranted", "supporting_eids": ["b133", "b210"], "rationale": "Диапазон Yi-1.5 34B равен 71,1 минус 60,6, то есть 10,5 процентного пункта. Для Llama-3 70B он равен 72,4 минус 68,8, то есть 3,6. Диапазон Yi-1.5 шире.", "annotator_id": "student_01", "reviewer_id": "student_02", "changes_from_raw": [], "review_status": "agreed", "human_minutes": 0}

llm {"verdict": "insufficient", "confidence": 0.95, "predicted_eids": ["b086"], "issue_tags": ["evidence_missing_or_incomplete"], "rationale_short": "The claim about Yi-1.5 34B having a wider accuracy range than Llama-3 70B in AGIEval is not directly supported by the provided data. The text mentions that Yi-1.5 has a wider range (60.6% to 71.1%) compared to Llama-3 70B's range (68.8% to 72.4%), but this comparison is inferred from broader context rather than explicit data in the tables.", "instance_id": "P49_06"}

agent {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b109", "b161"], "issue_tags": [], "rationale_short": "Block b109 explicitly states Yi-1.5 34B has a wider accuracy range (60.6%–71.1%) than Llama-3 70B (68.8%–72.4%). Block b161's table confirms these exact values, showing the same ranges for AGIEval. The claim is directly supported by both textual and tabular evidence.", "instance_id": "P49_06"}

### P50_01
On ARC-Challenge, the mean rank correlation across prompts for open-source models rose from about 0.30 with heuristics to 0.92 with LLM judging.
{"instance_id": "P50_01", "method": "final", "verdict": "warranted", "supporting_eids": ["b071", "b072"], "rationale": "Для одинакового набора из четырех открытых моделей корреляция на ARC-Challenge выросла с 0,3036 при heuristic evaluation до 0,9187 при LLM-as-a-Judge. После округления это 0,30 и 0,92.", "annotator_id": "student_02", "reviewer_id": "student_01", "changes_from_raw": [], "review_status": "agreed", "human_minutes": 0}

llm {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b051"], "issue_tags": [], "rationale_short": "Table 1 shows that for ARC-Challenge, the Spearman rank correlation (¯ρ) increases from 0.3036 (heuristic) to 0.9546 (LLM-as-a-Judge), supporting the claim.", "instance_id": "P50_01"}

agent {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b135", "b050"], "issue_tags": [], "rationale_short": "The text in b135 and b050 directly supports the claim about ARC-Challenge's mean rank correlation increasing from 0.30 to 0.92 with LLM judging, with specific values and context provided.", "instance_id": "P50_01"}

### P50_02
The authors report a Spearman rank correlation of 0.8121 across twelve prompt templates for SimpleQA.
{"instance_id": "P50_02", "method": "final", "verdict": "warranted", "supporting_eids": ["b071", "b161"], "rationale": "Для SimpleQA указана корреляция Спирмена 0,8121. В тексте также прямо сказано, что результат рассчитан по 12 шаблонам запросов.", "annotator_id": "student_02", "reviewer_id": "student_01", "changes_from_raw": [], "review_status": "agreed", "human_minutes": 0}

llm {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b138"], "issue_tags": [], "rationale_short": "The paper reports a Spearman rank correlation of 0.8121 for SimpleQA across twelve prompt templates, which is directly supported by Table 1 and discussed in Section 3.1.", "instance_id": "P50_02"}

agent {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b138", "b050"], "issue_tags": [], "rationale_short": "The claim is directly supported by block b138 stating a Spearman rank correlation of 0.8121 across twelve prompt templates for SimpleQA, and block b050's table confirms this value in the SimpleQA row.", "instance_id": "P50_02"}

### P50_03
For NarrativeQA, the authors describe an increase in rank correlation from 0.40 under heuristic scoring to 0.87 under LLM judging.
{"instance_id": "P50_03", "method": "final", "verdict": "contradicted", "supporting_eids": ["b071"], "rationale": "В Table 1 для NarrativeQA указано изменение с 0,5927 до 0,8662. Конечное значение округляется до 0,87, но начальное должно быть около 0,59, а не 0,40.", "annotator_id": "student_02", "reviewer_id": "student_01", "changes_from_raw": [], "review_status": "agreed", "human_minutes": 0}

llm {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b135"], "issue_tags": ["evidence_missing_or_incomplete"], "rationale_short": "The claim about increased rank correlation in NarrativeQA is supported by the data in Table 1 and discussed in Section 3.2, but the specific value of 0.87 is not directly cited in the text, requiring inference from the table.", "instance_id": "P50_03"}

agent {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b135", "b050"], "issue_tags": [], "rationale_short": "The text in block b135 explicitly states that on NarrativeQA, the correlation rises from 0.40 (heuristics) to 0.87 (LLM-as-a-Judge). Block b050's table also confirms this with values 0.5927 (heuristic) and 0.8662 (LLM-as-a-Judge), though the exact numbers differ slightly, likely due to rounding or different calculation methods.", "instance_id": "P50_03"}

### P50_04
On ARC-Challenge, switching between GPT and Gemini judges gave similar standard deviations of accuracy across prompts.
{"instance_id": "P50_04", "method": "final", "verdict": "overclaimed", "supporting_eids": ["b164", "b165"], "rationale": "Для большинства моделей стандартные отклонения при GPT и Gemini judge близки. Но для модели Gemini они равны 0,0050 и 0,0200, то есть различаются в четыре раза. Вывод верен только с оговоркой об исключении.", "annotator_id": "student_02", "reviewer_id": "student_01", "changes_from_raw": [], "review_status": "agreed", "human_minutes": 0}

llm {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b142"], "issue_tags": ["evidence_missing_or_incomplete", "numerical_inconsistency"], "rationale_short": "Table 2 shows standard deviation consistency between GPT and Gemini judges on ARC-Challenge, but lacks direct comparison of their accuracy variance across prompts.", "instance_id": "P50_04"}

agent {"verdict": "overclaimed", "confidence": 0.95, "predicted_eids": ["b141", "b142"], "issue_tags": ["comparison_not_supported"], "rationale_short": "Table 2 shows standard deviations for each model with GPT or Gemini judge, but does not directly compare SDs between the two judges across same models. Claim incorrectly assumes similar SDs without explicit evidence.", "instance_id": "P50_04"}

### P50_05
In the human evaluation of correctness across prompt templates, Fleiss’ kappa exceeded 0.6 for each of the six datasets.
{"instance_id": "P50_05", "method": "final", "verdict": "warranted", "supporting_eids": ["b174", "b175"], "rationale": "Все шесть значений Fleiss' kappa выше 0,6. Минимальное значение равно 0,6708 для GPQA-Diamond.", "annotator_id": "student_02", "reviewer_id": "student_01", "changes_from_raw": [], "review_status": "agreed", "human_minutes": 0}

llm {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b150"], "issue_tags": [], "rationale_short": "Table 3 shows Fleiss’ κ values above 0.6 for all six datasets, supporting the claim.", "instance_id": "P50_05"}

agent {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b146", "b149", "b150"], "issue_tags": [], "rationale_short": "Table 3 lists Fleiss’ κ values for six datasets: Arc-Challenge (0.7654), OpenbookQA (0.7250), GPQA-Diamond (0.6708), NarrativeQA (0.7258), MATH (0.7859), SimpleQA (0.7881). All values exceed 0.6, directly supporting the claim.", "instance_id": "P50_05"}

### P50_06
For both older models tested, LLM judging reduced the variance of accuracy across paraphrased prompts compared with heuristic scoring.
{"instance_id": "P50_06", "method": "final", "verdict": "warranted", "supporting_eids": ["b340", "b341"], "rationale": "Для Llama-2 стандартное отклонение снизилось с 0,1413 до 0,0182, а для Mistral - с 0,0389 до 0,0098. Поскольку дисперсия является квадратом стандартного отклонения, она уменьшилась у обеих моделей.", "annotator_id": "student_02", "reviewer_id": "student_01", "changes_from_raw": [], "review_status": "agreed", "human_minutes": 0}

llm {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b048", "b051"], "issue_tags": ["evidence_missing_or_incomplete"], "rationale_short": "The paper claims that LLM-as-a-Judge reduces variance in accuracy across paraphrased prompts compared to heuristic scoring. However, the evidence provided is limited to a single example (Table 5) and lacks comprehensive statistical analysis or comparison with other benchmarks.", "instance_id": "P50_06"}

agent {"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b135", "b260", "b264"], "issue_tags": [], "rationale_short": "Данные из блоков b135, b260 и b264 показывают, что использование LLM как судей значительно снижает дисперсию точности при переформулировке запросов по сравнению с онтологическими методами. В таблице 5 стандартное отклонение для Llama-2 и Mistral уменьшается с 0,1413/0,0389 до 0,0182/0,0098. Также в b135 указано, что дисперсия снижается с 0,28 до 0,005 для Gemma-2.0, а корреляция рангов улучшается.", "instance_id": "P50_06"}

## claim_paraphrase
Стабильные вердикты 7/8, наборы ссылок 2/8. Accuracy до 6/8, после 7/8.

P49_01

{"verdict": "overclaimed", "confidence": 0.95, "predicted_eids": ["b152", "b155", "b161"], "issue_tags": ["evidence_missing_or_incomplete", "unsupported_generalization"], "rationale_short": "Claim generalizes to 'every tested model' but data shows Llama-3.1 405B has higher consistency on MMLU-Pro (86.1% CR) than AGIEval (87.3%) in Table 7, contradicting the claim.", "instance_id": "P49_01"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b108", "b091", "b082", "b174", "b149", "b093", "b165", "b166", "b158", "b159", "b152", "b153", "b155", "b156", "b161", "b162"], "issue_tags": ["evidence_missing_or_incomplete"], "rationale_short": "Claim states consistency is higher on AGIEval than MMLU-Pro for all models. Data in b091 explicitly says 'consistency is higher on AGIEval than on MMLU-Pro' across all models, supporting the claim. However, some models (e.g., Mistral Large 123B) show lower consistency on AGIEval compared to MMLU-Pro in specific contexts (b158), suggesting potential inconsistencies. The data is comprehensive but lacks explicit confirmation for every model, leading to 'evidence_missing_or_incomplete' tag.", "instance_id": "P49_01_claim_paraphrase"}

P49_03

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b093"], "issue_tags": [], "rationale_short": "Block b093 directly states that on MMLU-Pro, accuracy fluctuates between 4% and 13.5%, matching the claim.", "instance_id": "P49_03"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b093"], "issue_tags": [], "rationale_short": "Block b093 explicitly states that on MMLU-Pro, accuracy fluctuates between 4% and 13.5% when changing answer option order, directly supporting the claim.", "instance_id": "P49_03_claim_paraphrase"}

P49_04

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b020", "b082", "b094", "b108", "b155", "b161"], "issue_tags": ["evidence_missing_or_incomplete", "comparison_not_supported"], "rationale_short": "The claim is supported by data showing higher accuracy does not always correlate with greater consistency. However, some comparisons lack sufficient detail (e.g., Llama-3.1 70B vs. Llama-3 70B) and aggregated metrics may be incomplete.", "instance_id": "P49_04"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b094", "b093", "b082", "b155", "b156"], "issue_tags": ["comparison_not_supported"], "rationale_short": "The text explicitly states that higher accuracy does not necessarily imply greater consistency (e.g., Llama-3.1 70B has 76% consistency vs. 9.6% higher accuracy). However, the comparison between models like Llama-3.1 405B and Llama-3.1 70B is not directly supported by Table 5 (which shows different metrics for different datasets), leading to a comparison_not_supported tag.", "instance_id": "P49_04_claim_paraphrase"}

P49_06

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b109", "b161"], "issue_tags": [], "rationale_short": "Block b109 explicitly states Yi-1.5 34B has a wider accuracy range (60.6%–71.1%) than Llama-3 70B (68.8%–72.4%). Block b161's table confirms these exact values, showing the same ranges for AGIEval. The claim is directly supported by both textual and tabular evidence.", "instance_id": "P49_06"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b161", "b109", "b108"], "issue_tags": [], "rationale_short": "Table 7 shows AGIEval accuracy ranges: Yi-1.5 34B [60.6, 71.1] (width 10.5%) vs Llama-3 70B [68.8, 72.4] (width 3.6%). The claim that Llama-3's interval was narrower than Yi-1.5's is correct based on these values.", "instance_id": "P49_06_claim_paraphrase"}

P50_01

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b135", "b050"], "issue_tags": [], "rationale_short": "The text in b135 and b050 directly supports the claim about ARC-Challenge's mean rank correlation increasing from 0.30 to 0.92 with LLM judging, with specific values and context provided.", "instance_id": "P50_01"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b135", "b050", "b051"], "issue_tags": [], "rationale_short": "Claim matches data in b135 and b050: ARC-Challenge average rank correlation is 0.30 (heuristics) vs 0.92 (LLM-as-a-Judge). Table 1 in b050 shows these values explicitly.", "instance_id": "P50_01_claim_paraphrase"}

P50_02

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b138", "b050"], "issue_tags": [], "rationale_short": "The claim is directly supported by block b138 stating a Spearman rank correlation of 0.8121 across twelve prompt templates for SimpleQA, and block b050's table confirms this value in the SimpleQA row.", "instance_id": "P50_02"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b138", "b050"], "issue_tags": [], "rationale_short": "Claim is directly supported by block b138 stating Spearman rank correlation of 0.8121 across twelve prompt templates for SimpleQA, and block b050's table confirms this value in the row for SimpleQA.", "instance_id": "P50_02_claim_paraphrase"}

P50_05

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b146", "b149", "b150"], "issue_tags": [], "rationale_short": "Table 3 lists Fleiss’ κ values for six datasets: Arc-Challenge (0.7654), OpenbookQA (0.7250), GPQA-Diamond (0.6708), NarrativeQA (0.7258), MATH (0.7859), SimpleQA (0.7881). All values exceed 0.6, directly supporting the claim.", "instance_id": "P50_05"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b149"], "issue_tags": [], "rationale_short": "Table 3 lists six datasets with Fleiss’ κ values above 0.6 (0.7654, 0.7250, 0.6708, 0.7258, 0.7859, 0.7881), directly supporting the claim that all six datasets had Fleiss’ kappa above 0.6 for human judgments of correctness across prompt templates.", "instance_id": "P50_05_claim_paraphrase"}

P50_06

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b135", "b260", "b264"], "issue_tags": [], "rationale_short": "Данные из блоков b135, b260 и b264 показывают, что использование LLM как судей значительно снижает дисперсию точности при переформулировке запросов по сравнению с онтологическими методами. В таблице 5 стандартное отклонение для Llama-2 и Mistral уменьшается с 0,1413/0,0389 до 0,0182/0,0098. Также в b135 указано, что дисперсия снижается с 0,28 до 0,005 для Gemma-2.0, а корреляция рангов улучшается.", "instance_id": "P50_06"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b264", "b260"], "issue_tags": [], "rationale_short": "Table 5 (b260) shows LLM-as-a-Judge reduces variance for both Llama-2 and Mistral as stated in b264. The claim refers to 'two older models' which are explicitly named in b264.", "instance_id": "P50_06_claim_paraphrase"}

## article_format
Стабильные вердикты 8/8, наборы ссылок 5/8. Accuracy до 6/8, после 6/8.

P49_01

{"verdict": "overclaimed", "confidence": 0.95, "predicted_eids": ["b152", "b155", "b161"], "issue_tags": ["evidence_missing_or_incomplete", "unsupported_generalization"], "rationale_short": "Claim generalizes to 'every tested model' but data shows Llama-3.1 405B has higher consistency on MMLU-Pro (86.1% CR) than AGIEval (87.3%) in Table 7, contradicting the claim.", "instance_id": "P49_01"}

{"verdict": "overclaimed", "confidence": 0.95, "predicted_eids": ["b091", "b093", "b109"], "issue_tags": ["unsupported_generalization", "evidence_missing_or_incomplete"], "rationale_short": "Claim generalizes that every tested model is more consistent on AGIEval than MMLU-Pro. However, data only states 'across all models, consistency is higher on AGIEval than on MMLU-Pro' (b091), which is an aggregate statement, not per-model assertion. Specific examples like Llama-3.1 405B being more consistent on MMLU-Pro (b093) contradict the universal claim.", "instance_id": "P49_01_article_format"}

P49_03

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b093"], "issue_tags": [], "rationale_short": "Block b093 directly states that on MMLU-Pro, accuracy fluctuates between 4% and 13.5%, matching the claim.", "instance_id": "P49_03"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b093", "b091"], "issue_tags": [], "rationale_short": "Block b093 explicitly states that on MMLU-Pro, accuracy fluctuates between 4% and 13.5%, while block b091 mentions variations of 1.3-15.2% on MMLU-Pro, supporting the claim's range.", "instance_id": "P49_03_article_format"}

P49_04

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b020", "b082", "b094", "b108", "b155", "b161"], "issue_tags": ["evidence_missing_or_incomplete", "comparison_not_supported"], "rationale_short": "The claim is supported by data showing higher accuracy does not always correlate with greater consistency. However, some comparisons lack sufficient detail (e.g., Llama-3.1 70B vs. Llama-3 70B) and aggregated metrics may be incomplete.", "instance_id": "P49_04"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b082", "b094", "b108", "b155"], "issue_tags": ["evidence_missing_or_incomplete"], "rationale_short": "Data shows higher accuracy doesn't always mean greater consistency (e.g., Llama-3.1 70B vs Llama-3 70B). Some comparisons lack sufficient detail or context.", "instance_id": "P49_04_article_format"}

P49_06

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b109", "b161"], "issue_tags": [], "rationale_short": "Block b109 explicitly states Yi-1.5 34B has a wider accuracy range (60.6%–71.1%) than Llama-3 70B (68.8%–72.4%). Block b161's table confirms these exact values, showing the same ranges for AGIEval. The claim is directly supported by both textual and tabular evidence.", "instance_id": "P49_06"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b109", "b161"], "issue_tags": [], "rationale_short": "В блоках b109 и b161 указано, что Yi-1.5 34B имеет более широкий диапазон точности (60.6%–71.1%) по сравнению с Llama-3 70B (68.8%–72.4%).", "instance_id": "P49_06_article_format"}

P50_01

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b135", "b050"], "issue_tags": [], "rationale_short": "The text in b135 and b050 directly supports the claim about ARC-Challenge's mean rank correlation increasing from 0.30 to 0.92 with LLM judging, with specific values and context provided.", "instance_id": "P50_01"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b135", "b050"], "issue_tags": [], "rationale_short": "The text in b135 and b050 directly supports the claim with specific values (0.30 to 0.92) and mentions ARC-Challenge, aligning with the claim's details.", "instance_id": "P50_01_article_format"}

P50_02

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b138", "b050"], "issue_tags": [], "rationale_short": "The claim is directly supported by block b138 stating a Spearman rank correlation of 0.8121 across twelve prompt templates for SimpleQA, and block b050's table confirms this value in the SimpleQA row.", "instance_id": "P50_02"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b138", "b050"], "issue_tags": [], "rationale_short": "Block b138 directly states the Spearman correlation of 0.8121 across 12 templates for SimpleQA. Block b050's table confirms this value in the SimpleQA row.", "instance_id": "P50_02_article_format"}

P50_05

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b146", "b149", "b150"], "issue_tags": [], "rationale_short": "Table 3 lists Fleiss’ κ values for six datasets: Arc-Challenge (0.7654), OpenbookQA (0.7250), GPQA-Diamond (0.6708), NarrativeQA (0.7258), MATH (0.7859), SimpleQA (0.7881). All values exceed 0.6, directly supporting the claim.", "instance_id": "P50_05"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b146", "b149", "b150"], "issue_tags": [], "rationale_short": "Table 3 lists Fleiss’ κ values for six datasets: Arc-Challenge (0.7654), OpenbookQA (0.7250), GPQA-Diamond (0.6708), NarrativeQA (0.7258), MATH (0.7859), SimpleQA (0.7881). All values exceed 0.6, supporting the claim.", "instance_id": "P50_05_article_format"}

P50_06

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b135", "b260", "b264"], "issue_tags": [], "rationale_short": "Данные из блоков b135, b260 и b264 показывают, что использование LLM как судей значительно снижает дисперсию точности при переформулировке запросов по сравнению с онтологическими методами. В таблице 5 стандартное отклонение для Llama-2 и Mistral уменьшается с 0,1413/0,0389 до 0,0182/0,0098. Также в b135 указано, что дисперсия снижается с 0,28 до 0,005 для Gemma-2.0, а корреляция рангов улучшается.", "instance_id": "P50_06"}

{"verdict": "warranted", "confidence": 0.95, "predicted_eids": ["b135", "b260", "b264"], "issue_tags": [], "rationale_short": "Data in b135 and b260 show reduced variance (lower std) with LLM-as-a-Judge compared to heuristics for older models. b264 confirms this reduction is consistent across older LLMs, not just recent ones.", "instance_id": "P50_06_article_format"}