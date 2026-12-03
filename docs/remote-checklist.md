# GitHub: воспроизведение истории

Локальные слияния в поставляемом bundle не являются GitHub Pull Request. Создавать PR нужно по независимым веткам из bundle и только после авторизации владельца.

1. Создать **пустой** публичный `konstmalinin-maker/design-patterns-demo`. MIT и .gitignore уже есть в первом коммите. Не инициализировать ещё один README.
2. Из клона bundle: `git remote rename origin evidence-bundle`, `git remote add origin https://github.com/konstmalinin-maker/design-patterns-demo.git`. При необходимости из проверенной копии перенести ссылки: `git branch setup evidence-bundle/setup`, так же для `pattern-baseline` и `feature/*`.
3. Начальный main: `git push origin setup:refs/heads/main`. Затем `git push origin feature/creational-factory feature/structural-adapter feature/behavioral-strategy feature/behavioral-observer`.
4. Создать и последовательно слить четыре самостоятельных PR в main, именно merge commit. В PR: задача, контракты, проверенные сценарии, ссылка на адресные тесты. Названия и темы:
   - `feat: add Factory Method pattern` — `feature/creational-factory`: email/SMS/push и новый зарегистрированный канал.
   - `feat: add Adapter pattern` — `feature/structural-adapter`: стабилизация интерфейса оплаты и округления.
   - `feat: add Strategy pattern` — `feature/behavioral-strategy`: три расчёта и смена метода в рантайме.
   - `feat: add Observer pattern` — `feature/behavioral-observer`: события и подписки для задания A.
5. `git fetch origin main; git switch -c final-integration origin/main; git cherry-pick pattern-baseline..main`. После локальных проверок: `git push -u origin final-integration`, открыть и смержить интеграционный PR. Это оставляет удалённую историю и отдельные PR настоящими.
6. На удалённом main проверить GitHub Actions, README и коммиты. Привязать новый тег `v1.0.0` к итоговому удалённому SHA и создать GitHub Release. Не публиковать одноимённый локальный тег, подготовленный до GitHub PR.
7. Подтвердить состояние PR через вкладку Pull requests / Closed, открыть каждого из четырёх и снять реальные скриншоты экранов с URL и состоянием Merged. Снять GitHub Actions с успешной матрицей, GitHub Release и итоговый граф. В частном отчёте заменить отметки «не опубликовано» реальными ссылками и вставить полученные изображения. Если независимо никто не проверял код, не описывать это как независимое review.
