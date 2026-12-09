# Календарная привязка когортного расчёта ATD / Calendar dating of the ATD cohort calculation

## Как читать 2034 и 2041 годы в §10.5

Всемирный демографический ряд ООН позволяет оценить численность поколений среди людей в возрасте 15–64 лет. Для каждой возрастной группы использованы численности мужчин и женщин. Поколение Z охватывает годы рождения с 1997 по 2012, поколение Альфа — с 2013 по 2024 включительно. В знаменатель входит всё население указанного возраста, включая людей за пределами рабочей силы. Возможность самостоятельно поддерживать смену курса оценивается отдельно по модели ATD.

Наименование года зависит от момента учёта. В годовых данных пакета **wpp2024** конец 31 декабря соответствует началу 1 января следующего года в таблицах ООН. В §10.5 ATD относит возрастную группу к году рождения по формуле «отчётный год ООН минус возраст». При подсчёте по завершённому возрасту на конец 31 декабря год рождения определяется как «пакетный год минус возраст». Пакетный год на единицу меньше отчётного года ООН, поэтому та же возрастная группа относится к соседней годовой когорте. В этой проверке меняется только правило отнесения людей к годам рождения. Возрастные веса, условия формирования, параметры наставничества и критерии перехода сохраняются. [Документация разработчиков wpp2024](https://github.com/PPgp/wpp2024#population-datasets)

| Что сравнивается | Годовая привязка ATD | Привязка к году рождения на конец 31 декабря |
|---|---:|---:|
| Доля Z и Альфы в строке ООН на 1 января 2034 года | 51,77% | 49,72% |
| Доля Z и Альфы в строке ООН на 1 января 2035 года | 53,72% | 51,69% |
| Условное окно утраты большинством способности самостоятельно поддерживать смену курса | 2034–2041 | 2035–2042 |
| Центральная оценка этого перехода | 2037 | 2038 |
| Переход для качества совместной работы при охвате помощью наставников 50% работы группы 20–34 лет | 2044 | 2045 |

Демографическое большинство приходится примерно на 2034 год. При календарном подсчёте по годам рождения 50% оказываются между началом 2034 и началом 2035 года. Величина **51,8%** относится к расчётному 2034 году в годовой привязке ATD. **2041 год** — поздняя граница условного окна для самостоятельной поддержки смены курса. Календарная чувствительность составляет около одного года. Помощь наставника сохраняет качество решения общей задачи и может отодвинуть пересечение соответствующего порога, хотя человек по-прежнему испытывает затруднения при самостоятельном продолжении изменений.

## How to read 2034 and 2041 in §10.5

The UN world population series gives the size of each generation among people aged 15–64. Each single-year age group is weighted by its male and female population counts. Generation Z comprises those born in 1997–2012 and Generation Alpha those born in 2013–2024, inclusive. The denominator includes everyone in this age range, including people outside the labour force. ATD uses a separate model to estimate the ability to sustain a change of course independently.

The year label depends on the reference instant. In the annual **wpp2024** package, the end of 31 December corresponds to the beginning of 1 January of the following year in the UN tables. In §10.5, ATD assigns each age group a birth year by subtracting age from the UN reference year. Subtracting completed age from the year ending on 31 December instead assigns the same age group to the adjacent birth cohort. The sensitivity calculation changes only this assignment. It retains the age weights, formative conditions, mentoring parameters and crossing criteria. [wpp2024 maintainers’ documentation](https://github.com/PPgp/wpp2024#population-datasets)

| Quantity | ATD annual convention | Calendar birth year at the end of 31 December |
|---|---:|---:|
| Share of Generations Z and Alpha in the UN row dated 1 January 2034 | 51.77% | 49.72% |
| Share of Generations Z and Alpha in the UN row dated 1 January 2035 | 53.72% | 51.69% |
| Conditional window in which a majority may lose the ability to sustain a change of course independently | 2034–2041 | 2035–2042 |
| Central estimate of that crossing | 2037 | 2038 |
| Crossing for joint-work quality when mentor support reaches 50% of work in the 20–34 age group | 2044 | 2045 |

The demographic majority is reached around 2034. Under the calendar birth-year convention, the two annual readings bracket 50% between the beginning of 2034 and the beginning of 2035. The **51.8%** figure is for model year 2034 under the ATD convention. **2041** is the late edge of the conditional window for sustaining a change of course independently. Calendar sensitivity is about one year. Mentors can sustain the quality of a shared solution and delay that crossing even when the person finds it difficult to continue the change independently.

[Годовой когортный расчёт / Annual cohort calculation](course_change_by_year.csv) · [Чувствительность когортного расчёта / Cohort sensitivity](course_change_sensitivity.csv) · [Данные и воспроизведение расчётов / Data and reproducible calculations](ATD-reproduction-20261122.zip)
