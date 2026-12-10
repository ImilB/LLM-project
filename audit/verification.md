# Проверка 12 утверждений по оригиналам
Черновик ИИ. Не является ручной или согласованной разметкой. Проверяется экспериментальный результат, включая числа, условия и область сравнения. Номера страниц указаны по PDF.

## P49_01 · warranted

In the prompt robustness experiment, every tested model was more consistent on AGIEval than on MMLU-Pro.

§4.1, PDF p. 5 · b152, b153

Таблица 4, с. 9. У всех девяти моделей CR выше на AGIEval. Разности в порядке строк в процентных пунктах составляют 6,3, 4,1, 8,3, 8,5, 9,7, 13,1, 12,2, 11,8 и 12,4. Все положительны.

## P49_02 · contradicted

The highest consistency rate on MATH across prompt variants was 69.8%.

§4.1, PDF p. 5 · b152, b153

Таблица 4, с. 9. Для MATH у Llama-3.1 405B указано 69,8%, но у Qwen-2 72B стоит 72,2%. У строки Qwen среднее 67,6 выходит за диапазон 52,1–65,2, а диапазон и CR повторяют MMLU-Pro. Возможна опечатка. Фиксируем противоречие с публикацией, истинный максимум по этим данным неизвестен.

## P49_03 · contradicted

Reordering the answer choices produced accuracy spreads of 4 to 13.5 percentage points on MMLU-Pro across the tested models.

§4.2, PDF p. 5 · b155, b156

Таблица 5, с. 10. Вычитание минимума из максимума на MMLU-Pro даёт 4,8, 4,1, 9,5, 6,2, 9,8, 6,4, 12,6, 10,5 и 13,7 п. п. Верхняя граница 13,5 нарушается у Qwen-2 7B (52,2 − 38,5). Трактуем границы как заявленные численные значения.

## P49_04 · warranted

Higher accuracy did not always imply greater consistency in the choice-order experiments.

§4.2, PDF p. 5 · b155, b156

Таблица 5, с. 10. На MMLU-Pro у Llama-3.1 8B средняя точность 46,2% и CR 59,6%, у Qwen-2 7B соответственно 44,4% и 65,9%. Первая модель точнее, но менее стабильна. Одного такого сравнения достаточно.

## P49_05 · contradicted

With non-greedy inference on MMLU-Pro, Llama-3.1 405B had the highest consistency rate at 83.3%.

§4.3, PDF p. 5 · b158, b159

Таблица 6, с. 10. При пяти seed и температуре 0,7 на MMLU-Pro у Llama-3.1 405B действительно 83,3% CR, но у Qwen-2 72B 86,9%, у Qwen-2 7B 92,5%. Ошибка в слове «наивысший».

## P49_06 · warranted

In the aggregated AGIEval results, Yi-1.5 34B had a wider accuracy range than Llama-3 70B.

§4.4, PDF p. 6 · b161, b162

Таблица 7, с. 11. На AGIEval ширина интервала Yi-1.5 34B равна 71,1 − 60,6 = 10,5 п. п. Для Llama-3 70B получаем 72,4 − 68,8 = 3,6 п. п. Разница ширин 6,9 п. п.

## P50_01 · warranted

On ARC-Challenge, the mean rank correlation across prompts for open-source models rose from about 0.30 with heuristics to 0.92 with LLM judging.

§3.2, PDF p. 4 · b050, b051

Таблица 1, с. 3. Для одних и тех же четырёх открытых моделей нужно взять значение в скобках. 0,3036 и 0,9187 округляются до 0,30 и 0,92. Число 0,9546 относится к другому составу моделей.

## P50_02 · warranted

The authors report a Spearman rank correlation of 0.8121 across twelve prompt templates for SimpleQA.

§3.2, PDF p. 4 · b050, b051, b156

Таблица 1, с. 3. В строке SimpleQA столбец LLM содержит 0,8121. Подпись определяет метрику как среднюю корреляцию Спирмена. В Limitations на с. 6 указаны 12 шаблонов для каждого набора.

## P50_03 · contradicted

For NarrativeQA, the authors describe an increase in rank correlation from 0.40 under heuristic scoring to 0.87 under LLM judging.

§3.2, PDF p. 4 · b050, b051

Таблица 1, с. 3. Для NarrativeQA указаны 0,5927 и 0,8662. Итог 0,87 согласуется, исходное 0,40 не получается округлением. Сноска ограничивает состав четырьмя моделями. Оценивается сам результат эксперимента. Как пересказ §3.2 фраза точна.

## P50_04 · overclaimed

On ARC-Challenge, switching between GPT and Gemini judges gave similar standard deviations of accuracy across prompts.

§3.3, PDF p. 4 · b141, b142

Таблица 2, с. 5. У шести из семи моделей абсолютная разница стандартных отклонений не превышает 0,0019. У Gemini она равна 0,0150 (0,0050 против 0,0200). Без оговорки об исключении общий вывод слишком широк. Это интерпретация, авторы не задали порог сходства.

## P50_05 · warranted

In the human evaluation of correctness across prompt templates, Fleiss’ kappa exceeded 0.6 for each of the six datasets.

§4, Observation 1, PDF p. 5 · b149, b150

Таблица 3, с. 5. Минимум среди шести отдельных наборов равен 0,6708 у GPQA-Diamond, что выше 0,6. Подпись подтверждает, что речь о κ Флейса между шаблонами. Строка Combined в минимум не входит.

## P50_06 · warranted

For both older models tested, LLM judging reduced the variance of accuracy across paraphrased prompts compared with heuristic scoring.

Appendix E, PDF p. 11 · b260, b261

Таблица 5, с. 11. У Llama-2 стандартное отклонение падает с 0,1413 до 0,0182, у Mistral с 0,0389 до 0,0098. Дисперсия равна квадрату стандартного отклонения, поэтому также уменьшается у обеих моделей.
