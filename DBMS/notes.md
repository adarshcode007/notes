# Database Management Systems (DBMS) — Notes

*(Concise, exam/interview-ready notes added after each topic.)*


---

## 1. What is a DBMS? (Beginner)

- **Why plain files (`.csv`/`.json`) fail:**
  1. **Redundancy & Inconsistency:** Same data duplicated across files disagrees when only one copy is updated.
  2. **Slow Searching:** Linear scans over millions of rows (no indexes).
  3. **No Concurrency Control:** Race conditions when multiple users update at once.
  4. **No Crash Recovery:** Power cut mid-write leaves corrupted files.
- **DBMS:** Software sitting between apps and disk files (PostgreSQL, MySQL, SQLite, MongoDB) providing fast queries (indexes), safe concurrency (locks/transactions), integrity rules, and crash recovery.
- **Relational (SQL) vs. NoSQL:**
  - **SQL (PostgreSQL, MySQL, SQLite):** Tables with fixed schema, linked by keys/joins; best for banking, orders, strict consistency.
  - **NoSQL (MongoDB, Redis, Cassandra):** Flexible documents / Key–Value / wide-column; best for caches, fast-changing schemas, massive horizontal scale.

- **Common mistakes:** Thinking a DBMS is just a "folder of spreadsheets" (its real superpowers are concurrency control, crash recovery, and indexed queries).
- **Interview/exam one-liner:** *"A DBMS solves plain-file redundancy, slow search, race conditions, and crash corruption—with SQL offering strict relational schemas and NoSQL offering flexible, horizontally scalable models."*

---

## 2. Tables, Schemas & Keys (Beginner)

- **Table (Relation), Column (Attribute), Row (Tuple), Schema:** Schema defines the table name, columns, data types, and constraints.
- **Super Key:** Any set of columns that uniquely identifies a row (may have extra redundant columns, e.g., `(user_id, name)`).
- **Candidate Key:** A **minimal** Super Key (no extra columns; unique & not null — e.g., `user_id`, `email`).
- **Primary Key (PK):** The **1** Candidate Key chosen as the main row ID (**`UNIQUE` + `NOT NULL`**, max **1** per table).
- **Alternate / `UNIQUE` Key:** Other Candidate Keys not chosen as PK; a table can have multiple `UNIQUE` columns and they typically allow `NULL`s.
- **Composite Key:** A key made of 2+ columns together, e.g., `(student_id, course_id)` in a Many-to-Many `Enrollments` table.
- **Foreign Key (FK):** Column in Table B referencing the PK of Table A (`Orders.user_id → Users.user_id`). Enforces **Referential Integrity** (blocks inserting orphan child rows or deleting referenced parent rows by default).

- **Common mistakes:** Calling `(id, name)` a Candidate Key (it's a Super Key because `name` is redundant), or forgetting that `UNIQUE` columns can be `NULL` while a PK cannot.
- **Interview/exam one-liner:** *"Candidate keys are minimal unique identifiers, the Primary Key is the one chosen (`NOT NULL + UNIQUE`), Composite Keys combine columns for M:N tables, and Foreign Keys enforce Referential Integrity."*

---

## 3. SQL Basics (Beginner)

- **Sub-Languages:**
  - **DDL (Structure):** `CREATE`, `ALTER`, `DROP` (deletes table + data), `TRUNCATE` (fast wipe of all rows, **keeps empty table**).
  - **DML (Rows/CRUD):** `INSERT`, `SELECT`, `UPDATE`, `DELETE` (supports `WHERE`, slower row-by-row).
  - **DCL / TCL:** `GRANT`/`REVOKE`, `COMMIT`/`ROLLBACK`.
- **Written vs. Execution Order:**
  - Written: `SELECT → FROM → WHERE → ORDER BY → LIMIT`
  - Executed: **`FROM → WHERE → SELECT → ORDER BY → LIMIT`** *(that's why `SELECT` aliases can't be used in `WHERE`, but work in `ORDER BY`!)*
- **Key Traps:**
  - Use `=` for values (`dept = 'Engineering'`), and **`IS NULL` / `IS NOT NULL`** for `NULL` (`= NULL` never matches!).
  - `ORDER BY` defaults to **`ASC`**; add **`DESC`** for highest-first.
  - Never omit `WHERE` on `UPDATE` or `DELETE` unless you want to modify/wipe every row.

- **Common mistakes:** Thinking `TRUNCATE` deletes the table structure (only `DROP` does), writing `= NULL` instead of `IS NULL`, or forgetting `DESC` for top-N queries.
- **Interview/exam one-liner:** *"SQL executes `FROM → WHERE → SELECT → ORDER BY → LIMIT`, uses `IS NULL` for null checks, and distinguishes row-by-row `DELETE` from fast `TRUNCATE` (keeps table) and `DROP` (removes table)."*

---

## 4. Aggregations & Grouping (Beginner)

- **Aggregates & `NULL`s:**
  - `COUNT(*)` counts **every row** (including `NULL`s).
  - `COUNT(col)`, `SUM(col)`, `AVG(col)`, `MIN(col)`, `MAX(col)` **ignore `NULL`s**.
- **Execution Order:** `FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT`.
- **`WHERE` vs. `HAVING`:**
  - **`WHERE`** filters individual rows **before** grouping (cannot use aggregates like `AVG()`).
  - **`HAVING`** filters entire groups **after** `GROUP BY` (used for `COUNT(*) > 5`, `SUM(amount) > 500`).
- **Golden Rule of `GROUP BY`:** Every non-aggregated column in `SELECT` must be included in `GROUP BY`.

- **Common mistakes:** Putting `AVG()`/`SUM()` inside `WHERE` instead of `HAVING`, or expecting `AVG(col)` to treat `NULL` as `0`.
- **Interview/exam one-liner:** *"`WHERE` filters rows before `GROUP BY`, `HAVING` filters groups after `GROUP BY`, and `COUNT(*)` counts `NULL`s while `COUNT(col)`/`AVG(col)` skip them."*

---

## 5. Joins & Relationships (Beginner)

- **Relationship Cardinalities & FK Placement:**
  - **`1:1`:** FK in either table (with `UNIQUE`).
  - **`1:N`:** FK **ALWAYS goes on the "Many" side** (e.g., `Employees.dept_id → Departments.dept_id`, NOT `emp_id` in `Departments`!).
  - **`M:N`:** Requires a **Junction / Bridge Table** with 2 FKs (e.g., `BookAuthors(book_id, author_id)`).
- **4 Core Joins:**
  - **`INNER JOIN`:** Only matching rows in both A and B.
  - **`LEFT JOIN`:** All rows from A + matching B (`NULL` if no match). Use `LEFT JOIN ... WHERE B.id IS NULL` to find rows in A with **0 matches** in B.
  - **`RIGHT JOIN`:** All rows from B + matching A (`NULL` if no match).
  - **`FULL OUTER JOIN`:** All rows from both A and B (`NULL` on either gap).
- **Duplicate matches:** If `A.id = 1` matches two rows in `B` (`1, 1`), the join produces **2 rows** for `id = 1`.

- **Common mistakes:** Putting the `1:N` Foreign Key on the `"1"` side instead of the `"Many"` side, or forgetting a Junction Table for `M:N`.
- **Interview/exam one-liner:** *"In `1:N`, the Foreign Key always lives on the Many side; `M:N` requires a junction table; `LEFT JOIN` keeps unmatched left rows (`WHERE right.id IS NULL` finds anti-matches)."*
