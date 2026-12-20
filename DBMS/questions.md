# Database Management Systems (DBMS) — Question Log

Total: 6 | 🔴 6 | 🟡 0 | 🟢 0

---

### Q1 — Tables, Schemas & Keys — Beginner
- **Date:** 2026-12-19
- **Why logged:** flagged by me
- **Question:** `Orders.user_id` is a Foreign Key to `Users(user_id)`. What happens if you (1) `INSERT` an order with nonexistent `user_id = 999`, or (2) `DELETE` user `5` while `Orders` still references `user_id = 5`?
- **My answer:** (1) Throws an error because FK can't point to a nonexistent user. (2) Blocks the `DELETE` with a foreign key constraint error by default.
- **Correct answer:** Both fail with a **Foreign Key / Referential Integrity error** by default—you can't create orphan child rows on `INSERT` or leave orphan child rows on `DELETE` (unless `ON DELETE CASCADE` / `SET NULL` is set).
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Foreign Keys enforce **Referential Integrity** across both `INSERT` and `DELETE`.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q2 — Tables, Schemas & Keys — Beginner
- **Date:** 2026-12-19
- **Why logged:** flagged by me
- **Question:** (1) Can a Primary Key be `NULL` or appear twice in a table, and how does `UNIQUE` differ? (2) Why does `Enrollments(student_id, course_id)` need a Composite Key?
- **My answer:** (1) PK can never be NULL and max 1 per table; `UNIQUE` must be unique and can be NULL. (2) One student can enroll in many courses and one course has many students, so `(student_id, course_id)` is used as a Composite Primary Key.
- **Correct answer:** (1) **Primary Key:** strictly `UNIQUE + NOT NULL`, max **1** per table. **`UNIQUE` constraint:** can have **multiple** per table and typically allows `NULL`s (since `NULL != NULL` in SQL). (2) In a Many-to-Many table like `Enrollments`, neither `student_id` nor `course_id` alone is unique across rows—so **`(student_id, course_id)`** forms a **Composite Primary Key** (which also prevents enrolling in the same course twice).
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* PK = 1 per table (`NOT NULL + UNIQUE`); `UNIQUE` = multiple allowed, `NULL` allowed; Composite Key = 2+ columns together form the unique ID.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q3 — SQL Basics — Beginner
- **Date:** 2026-12-20
- **Why logged:** partial
- **Question:** Write a `SELECT` query for `Employees` to find the top 3 highest-paid employees in `'Engineering'` where `manager_id` is null.
- **My answer:** `select * from Employees where dept is 'Engineering' and manager_id is null order by salary limit 3;`
- **Correct answer:** `SELECT * FROM Employees WHERE dept = 'Engineering' AND manager_id IS NULL ORDER BY salary DESC LIMIT 3;`
- **Why I got it wrong / key insight:** Use **`=`** for values (`dept = 'Engineering'`), reserve **`IS`** for `NULL` (`IS NULL`), and add **`DESC`** on `ORDER BY` when you want highest first (default is `ASC`).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q4 — SQL Basics — Beginner
- **Date:** 2026-12-20
- **Why logged:** partial
- **Question:** Difference between `DELETE FROM Users;`, `TRUNCATE TABLE Users;`, and `DROP TABLE Users;`?
- **My answer:** `DELETE` preserves table structure, while `TRUNCATE` and `DROP` delete both data and table structure.
- **Correct answer:** **`DELETE`** (DML): deletes rows (supports `WHERE`, slower row-by-row, keeps table). **`TRUNCATE`** (DDL): fast bulk-wipe of *all* rows, **keeps the empty table structure** (no `WHERE`). **`DROP`** (DDL): deletes **both** all data **and** the entire table structure/schema.
- **Why I got it wrong / key insight:** `TRUNCATE` **keeps** the empty table (only `DROP` removes the table structure itself!).
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q5 — Aggregations & Grouping — Beginner
- **Date:** 2026-12-20
- **Why logged:** flagged by me
- **Question:** Why does `WHERE AVG(salary) > 80000` fail while `HAVING AVG(salary) > 80000` works, and when do you use `WHERE` vs. `HAVING`?
- **My answer:** `A` fails because `WHERE` executes before `GROUP BY`; use `WHERE` to filter individual rows and `HAVING` to filter grouped buckets.
- **Correct answer:** **`WHERE`** runs **before** `GROUP BY` to filter individual rows (so aggregate functions like `AVG()` aren't allowed in `WHERE`). **`HAVING`** runs **after** `GROUP BY` to filter entire aggregated groups.
- **Why I got it wrong / key insight:** *(Answered correctly — flagged for revision)* Execution order: `FROM → WHERE → GROUP BY → HAVING → SELECT`.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*

### Q6 — Joins & Relationships — Beginner
- **Date:** 2026-12-20
- **Why logged:** wrong, flagged by me
- **Question:** Classify & place Foreign Keys for: (1) `Authors` ↔ `Books` (multiple authors per book, multiple books per author); (2) `Departments` ↔ `Employees` (1 dept has many employees).
- **My answer:** (1) `1:N` with `author_id` FK in `Books`; (2) `N:1` with `emp_id` FK in `Departments`.
- **Correct answer:** (1) **`M:N`** → needs a **Junction Table `BookAuthors(book_id, author_id)`** with both FKs (`1:N` only allows 1 author per book). (2) **`1:N`** (`1` Dept → `Many` Employees) → FK **`dept_id`** goes on the **"Many" side (`Employees`)**, NOT in `Departments`!
- **Why I got it wrong / key insight:** Golden rule: for **`1:N`**, the FK **always** goes on the **"Many"** side; for **`M:N`**, you **always** need a separate Junction/Bridge table.
- **Status:** 🔴 To revise
- **Revision history:** *(none yet)*
