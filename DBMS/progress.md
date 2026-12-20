# Database Management Systems (DBMS) — Progress

- **Subject:** Database Management Systems (DBMS)
- **Current Level:** Beginner
- **Current Topic:** 6. ER Modeling & Conceptual Design
- **Last Session Date:** 2026-12-20
- **Overall Completion:** 24% (5 / 21 topics)

---

## Roadmap

### Beginner — Vocabulary, mental models, "what & why"
> **Exit check:** Can explain each topic in own words; quiz score >= 70%

| # | Topic | Status | Quiz | Code demo | Notes |
|---|---|---|---|---|---|
| 1 | What is a DBMS? (File-System Problems, Relational vs. NoSQL) | ✅ Done | 3/3 (100%) | — *(theory)* | [notes.md](notes.md#1-what-is-a-dbms-beginner) |
| 2 | Tables, Schemas & Keys (Primary, Foreign, Candidate, Unique) | ✅ Done | 3/3 (100%) | — | [notes.md](notes.md#2-tables-schemas--keys-beginner) |
| 3 | SQL Basics (DDL/DML, SELECT, WHERE, ORDER BY, CRUD) | ✅ Done | 2/3 (67%) | — | [notes.md](notes.md#3-sql-basics-beginner) |
| 4 | Aggregations & Grouping (COUNT/SUM/AVG, GROUP BY, HAVING) | ✅ Done | 3/3 (100%) | — | [notes.md](notes.md#4-aggregations--grouping-beginner) |
| 5 | Joins & Relationships (1:1, 1:N, M:N, INNER/LEFT/RIGHT/FULL) | ✅ Done | 2/3 (67%) | — | [notes.md](notes.md#5-joins--relationships-beginner) |
| 6 | ER Modeling & Conceptual Design (Entities, Relationships, Cardinality) | ⬜ Not started | — | — | — |
| 7 | Constraints & Views (NOT NULL, CHECK, Referential Integrity, Views) | ⬜ Not started | — | — | — |

### Intermediate — "How" it works, trade-offs, standard problems
> **Exit check:** Can solve typical interview/exam problems; quiz score >= 75%

| # | Topic | Status | Quiz | Code demo | Notes |
|---|---|---|---|---|---|
| 1 | Subqueries, CTEs & Window Functions (WITH, ROW_NUMBER, RANK, OVER) | ⬜ Not started | — | — | — |
| 2 | Functional Dependencies & Normalization (1NF, 2NF, 3NF, BCNF) | ⬜ Not started | — | — | — |
| 3 | Indexing Basics (Full Scan vs. B-Tree Seek, Composite & Covering) | ⬜ Not started | — | — | — |
| 4 | Transactions & ACID Properties (Atomicity, Consistency, Isolation, Durability) | ⬜ Not started | — | — | — |
| 5 | Concurrency Anomalies & Isolation Levels (Dirty/Phantom Reads, Levels) | ⬜ Not started | — | — | — |
| 6 | Locking & Deadlocks in DBMS (Shared/Exclusive, 2PL, Wait-For Graph) | ⬜ Not started | — | — | — |
| 7 | Query Execution & Optimization (EXPLAIN, Join Algorithms, Cardinality) | ⬜ Not started | — | — | — |

### Advanced — Internals, edge cases, design decisions, real systems
> **Exit check:** Can reason about trade-offs and debug scenarios; quiz score >= 80%

| # | Topic | Status | Quiz | Code demo | Notes |
|---|---|---|---|---|---|
| 1 | Storage Engines: B+ Trees vs. LSM Trees (Compaction, Bloom Filters) | ⬜ Not started | — | — | — |
| 2 | MVCC & Snapshot Isolation (Row Versions, Write Skew) | ⬜ Not started | — | — | — |
| 3 | Write-Ahead Logging (WAL) & Crash Recovery (ARIES, Checkpoints) | ⬜ Not started | — | — | — |
| 4 | Partitioning & Sharding (Range, Hash, Consistent Hashing) | ⬜ Not started | — | — | — |
| 5 | Replication & High Availability (Leader-Follower, Lag, Failover) | ⬜ Not started | — | — | — |
| 6 | Distributed Transactions & Consensus (2PC, CAP/PACELC, Raft) | ⬜ Not started | — | — | — |
| 7 | NoSQL & Modern DB Trade-offs (Document, KV, Columnar, Time-Series) | ⬜ Not started | — | — | — |

---

## Session Log
| Date | Topics Covered | Score | Next |
|---|---|---|---|
| 2026-12-19 | Setup DBMS folder and roadmap | — | Start Beginner #1: What is a DBMS? |
| 2026-12-19 | Beginner #1: What is a DBMS? | 3/3 (100%) | Beginner #2: Tables, Schemas & Keys |
| 2026-12-19 | Beginner #2: Tables, Schemas & Keys | 3/3 (100%) | Beginner #3: SQL Basics |
| 2026-12-20 | Beginner #3: SQL Basics | 2/3 (67%) | Beginner #4: Aggregations & Grouping |
| 2026-12-20 | Beginner #4: Aggregations & Grouping | 3/3 (100%) | Beginner #5: Joins & Relationships |
| 2026-12-20 | Beginner #5: Joins & Relationships | 2/3 (67%) | Beginner #6: ER Modeling & Conceptual Design |

---

## Weak Areas
- **SQL `=` vs. `IS NULL` & `ORDER BY DESC`** (Q3) — use `=` for values, `IS NULL` for nulls, `DESC` for top-N.
- **`DELETE` vs. `TRUNCATE` vs. `DROP`** (Q4) — `TRUNCATE` keeps the empty table; only `DROP` removes the table structure.
- **FK placement (`1:N`) & Junction Tables (`M:N`)** (Q6) — In `1:N`, FK always goes on the **Many** side; `M:N` needs a separate Junction Table.
