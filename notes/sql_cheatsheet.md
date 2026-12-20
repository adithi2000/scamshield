# SQL cheat sheet (for safety: Codility can include SQL tasks)

Example tables used below:
```
employees(id, name, dept_id, salary, manager_id)
departments(id, name)
```

## 1. Reading rows
```sql
SELECT name, salary FROM employees;            -- some columns
SELECT * FROM employees;                       -- all columns
SELECT DISTINCT dept_id FROM employees;        -- unique values only
```

## 2. Filtering: WHERE
```sql
SELECT name FROM employees WHERE salary > 50000;
SELECT name FROM employees WHERE dept_id = 2 AND salary >= 40000;
SELECT name FROM employees WHERE dept_id IN (1, 3);
SELECT name FROM employees WHERE salary BETWEEN 30000 AND 60000;   -- both ends included
SELECT name FROM employees WHERE name LIKE 'A%';                   -- starts with A (% = anything)
SELECT name FROM employees WHERE manager_id IS NULL;               -- ⚠️ never "= NULL"
```

## 3. Sorting and limiting
```sql
SELECT name, salary FROM employees ORDER BY salary DESC;            -- highest first
SELECT name, salary FROM employees ORDER BY salary DESC, name ASC;  -- ties broken by name
SELECT name FROM employees ORDER BY salary DESC LIMIT 3;            -- top 3
```

## 4. Aggregates: one number from many rows
```sql
SELECT COUNT(*) FROM employees;              -- number of rows
SELECT COUNT(manager_id) FROM employees;     -- counts only NON-NULL values
SELECT SUM(salary), AVG(salary), MIN(salary), MAX(salary) FROM employees;
```

## 5. GROUP BY: one result row per group (like a dict of counts in Python!)
```sql
SELECT dept_id, COUNT(*) AS num_people, AVG(salary) AS avg_salary
FROM employees
GROUP BY dept_id;
```
Rule: every column in SELECT is either **in the GROUP BY** or **inside an aggregate**.

## 6. HAVING: filter GROUPS (WHERE filters ROWS)
```sql
SELECT dept_id, COUNT(*) AS num_people
FROM employees
GROUP BY dept_id
HAVING COUNT(*) > 5;          -- departments with more than 5 people
```
| | WHERE | HAVING |
|---|---|---|
| filters | rows, **before** grouping | groups, **after** grouping |
| can use COUNT/SUM? | no | yes |

## 7. JOIN: combine tables
```sql
-- INNER JOIN: only rows that match in BOTH tables
SELECT e.name, d.name AS dept
FROM employees e
JOIN departments d ON e.dept_id = d.id;

-- LEFT JOIN: ALL rows from the left table; NULL where there's no match
SELECT d.name, COUNT(e.id) AS num_people
FROM departments d
LEFT JOIN employees e ON e.dept_id = d.id
GROUP BY d.name;               -- departments with 0 people still appear (COUNT(e.id) = 0)

-- SELF JOIN: an employee with their manager's name
SELECT e.name, m.name AS manager
FROM employees e
LEFT JOIN employees m ON e.manager_id = m.id;
```
| JOIN | keeps |
|---|---|
| `JOIN` / `INNER JOIN` | only matches |
| `LEFT JOIN` | everything on the left + matches (NULLs otherwise) |
| `RIGHT JOIN` | everything on the right + matches |
| `FULL OUTER JOIN` | everything from both |

## 8. Subqueries
```sql
-- earning more than the average
SELECT name FROM employees
WHERE salary > (SELECT AVG(salary) FROM employees);

-- second highest salary
SELECT MAX(salary) FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```

## 9. Order SQL runs in (explains most errors)
`FROM → JOIN → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT`
That's why WHERE can't use COUNT() (grouping hasn't happened yet), and why ORDER BY can use a SELECT alias.

## 10. Classic task types
| Task | Tool |
|---|---|
| top N / highest | `ORDER BY … DESC LIMIT N` |
| count per category | `GROUP BY` + `COUNT` |
| categories with more than X | `GROUP BY` + `HAVING` |
| "including those with none" | `LEFT JOIN` + `COUNT(right.id)` |
| "rows with no match" | `LEFT JOIN … WHERE right.id IS NULL` |
| compare to an average / max | subquery |
| employee + manager | self join |

## ⚠️ Traps
- `= NULL` never matches → use `IS NULL` / `IS NOT NULL`.
- `COUNT(*)` counts all rows; `COUNT(col)` skips NULLs.
- Filtering on an aggregate → `HAVING`, not `WHERE`.
- INNER JOIN silently **drops** rows without a match → use LEFT JOIN when the task says "all" / "including".
- Integer division in some databases: `AVG` is fine, but `a / b` with integers may round down → multiply by `1.0`.
- Ties: does the task want all tied rows, or exactly N?
