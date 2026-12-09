# ATD. Расчёт сценарных траекторий и когортного окна / Reproducing the ATD scenarios

В распакованном каталоге выполните `python -m pip install -r requirements.txt`, затем `python reproduce.py`. При установленных зависимостях воспроизведение работает автономно. Программа проверяет SHA-256 входов и сохраняет результаты в `output/`. Ожидаемые контрольные суммы числовых рядов приведены в `expected.json`; переводы строк нормализуются при сверке.

From the extracted directory, install the packages in `requirements.txt` and run `python reproduce.py`. With the dependencies installed, the run is offline. The script verifies input and implementation fingerprints, executes both models and checks the four annual and sensitivity tables. All paths are relative to the extracted directory.

## Постепенное внедрение / Gradual practice adoption

После 2025 года доля перешедшей работы `F(t) = 1 − 2^(−(t/5)²)`. В группе со стажем `a` степень закрепления `q(a) = 1 − 2^(−a/7)`. Группа наследует текущие спрос, ёмкость и долг при переходе. Итоговый разрыв равен взвешенной разности спроса и ёмкости. Первичное закрытие начинается с первого из пяти неположительных годовых значений подряд; устойчивое сохраняется до 2100 года. Историческое продолжение после 2030 года задано условной кривой насыщения. См. `models/practice/run.py` и `cohort_kernel.py`.

The model tracks work by year of adoption. Half of the work adopts in five years, and half of each group's norm consolidates over seven years after entry. `gap_transition` contains the conditional annual trajectory. `gap_saved` is the simultaneous-adoption structural control. `sensitivity.csv` includes alternative adoption and consolidation schedules. These timescales are scenario assumptions.

## Когортное окно и помощь старших / Cohort course change and mentoring

Для населения мира 15–64 лет используются возрастные веса WPP 2024, формирующая экспозиция P09b и доступность носителей прежней нормы P09bR1. Учтены диапазоны годов рождения Z (1997–2012) и Альфы (2013–2024). Для средней экспозиции `E` условное большинство достигается при `(1+r)E > 1`. В центральном варианте `r=1`, умеренная чувствительность `r=3/4…4/3`. Для совместной работы из `E` вычитается произведение охвата помощи, сохранности опыта у старших и взвешенной экспозиции младших работников. Это условная компенсация, пока старшие участвуют. Годы первого пересечения определяются по годовым данным. Демографические веса и сценарные показатели имеют разные единицы.

United Nations Department of Economic and Social Affairs, Population Division, World Population Prospects 2024 (world single-age population; ATD P08 extract, PPgp mirror). The P09b exposure weights and the P09bR1 reference parameters are model inputs. `models/cohort/course_change.py` shows the mapping from exposure to the majority threshold and the separate joint-work calculation. `relative_horizon_loss_*` fields encode relative cohort exposure under the specified parameters. Absolute complexity levels and behavioral probabilities are unmeasured.

## Результаты / Output

- `output/practice/annual_comparison.csv` (304 строки / rows), `output/practice/sensitivity.csv` (48).
- `output/cohort/course_change_by_year.csv` (41), `output/cohort/course_change_sensitivity.csv` (300).
- `output/practice/verification.json` and `output/cohort/course_change_checks.json` record parameter checks and cohort crossing years.
