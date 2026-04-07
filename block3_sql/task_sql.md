# Блок 3: SQL

## Задание 1: Абитуриенты

Есть таблица examination с двумя полями: id (id абитуриента), scores (кол-во набранных баллов дополнительного вступительного испытания от 0 до 100).
Требуется реализовать запрос, который создаёт колонку с позицией абитуриента в общем рейтинге.

### Решение:

```sql
SELECT id, scores, RANK() OVER (ORDER BY scores DESC) as position
FROM examination ORDER BY scores DESC, id ASC
```

## Задание 2: FULL JOIN

Представьте две таблицы: первая содержит 30 строк, а вторая — 20 строк. Мы выполняем операцию FULL JOIN между ними.
Какой диапазон возможного количества строк может быть в результирующей таблице, если учесть, что ключи для соединения могут быть как полностью совпадающими, так и абсолютно уникальными?

### Ответ:

Возможное количество строк в результирующей таблице: от 30 до 600

## Задание 3: Покупки

create table account
(
    id integer, -- ID счета
    client_id integer, -- ID клиента
    open_dt date, -- дата открытия счета
    close_dt date -- дата закрытия счета
)

create table transaction
(
    id integer,  -- ID транзакции
    account_id integer,  -- ID счета
    transaction_date date,  -- дата транзакции
    amount numeric(10,2), -- сумма транзакции
    type varchar(3) -- тип транзакции
)

Вывести ID клиентов, которые за последний месяц по всем своим счетам совершили покупок меньше, чем на 5000 рублей.
Без использования подзапросов и оконных функций.

### Ответ:

```sql
SELECT client_id FROM account a LEFT JOIN transaction t 
ON a.id = t.account_id AND transaction_date >= CURRENT_DATE - INTERVAL '1 month' AND transaction_date < CURRENT_DATE
GROUP BY client_id
HAVING SUM(amount) < 5000
ORDER BY client_id

```

В условии явно не указано, нужно ли учитывать клиентов, которые совсем не совершили покупок за последний месяц. Если нужно, тогда нужно добавить проверку суммы транзакций на NULL:

```sql
SELECT client_id FROM account a LEFT JOIN transaction t 
ON a.id = t.account_id AND transaction_date >= CURRENT_DATE - INTERVAL '1 month' AND transaction_date < CURRENT_DATE
GROUP BY client_id
HAVING COALESCE(SUM(amount), 0) < 5000
ORDER BY client_id

```