# Edgar Benedetto

**Data Engineer & Full Stack Developer** · 5+ years of experience · Honduras (UTC−6) · Open to remote roles<br>
Spanish (native) · English (B2)

I build data pipelines, backend services and the web apps on top of them for regulated industries: banking and pharmaceutical retail.
Day to day I work with Python, SQL Server, Java Spring Boot, FastAPI and Power BI, on Azure and AWS.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Edgar_Benedetto-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/edgar-josu%C3%A9-benedetto-godoy-5b35b695/)
[![YouTube](https://img.shields.io/badge/YouTube-BSCode-FF0000?logo=youtube&logoColor=white)](https://www.youtube.com/@bscode9711)

## What I've delivered

- **Banking microservices (BAC Latam, 2022–2025).** Java Spring Boot services for the online banking platform, layered with DTOs, secured with Spring Security (BCrypt, role-based access). I coordinated zero-downtime releases with rollback plans under 5 minutes.
- **Observability (BAC Latam).** Power BI telemetry dashboards on SQL Server that let infrastructure teams spot P95/P99 latency regressions in under 5 minutes. Metrics shipped to Azure Application Insights and AWS CloudWatch (boto3).
- **SQL performance (Ficohsa, 2021–2022).** Rewrote analytical T-SQL over multi-million-row collections tables; operational reports went from 40 minutes to seconds.
- **Data pipeline technical assessment (pharmaceutical retail, 2026).** Python + SQLAlchemy pipeline that consolidated 95,400+ purchase-order records from SQL Server and partitioned CSV files with 0 duplicates in the target. Incremental loads with an 18-month lookback window and UPSERT cut processing time by about 80% compared with full refreshes; the assessment scored it 9.2/10. The client data is private: [multi-source-orders-etl](https://github.com/benedetto597/multi-source-orders-etl) reproduces the problem with synthetic data.

## Stack

| Area | Tools |
|---|---|
| Data | Python, Pandas, SQLAlchemy, Alembic, SQL Server / T-SQL, Oracle PL/SQL, PostgreSQL, MySQL, SSIS, Pentaho, Power BI (DAX) |
| Backend | FastAPI, Java, Spring Boot, Spring Security, REST APIs, Pytest |
| Cloud | AWS (S3, CloudWatch), Azure (ADLS Gen2, Application Insights) |
| Practices | Dimensional modeling, Git Flow, Scrum, production release management, secure coding (OWASP) |

## Featured projects

| Project | What it shows | Stack |
|---|---|---|
| [multi-source-orders-etl](https://github.com/benedetto597/multi-source-orders-etl) | ETL that merges a legacy SQL source with schema drift and monthly CSV drops into one deduplicated, validated table; full refresh and incremental watermark + upsert; synthetic data, CI. | Python, Pandas, SQLAlchemy, SQLite |
| [bscode-trend-radar](https://github.com/benedetto597/bscode-trend-radar) | Medallion warehouse that ingests YouTube, GitHub and vidIQ data into bronze/silver/gold layers, models it with tested dbt SQL on DuckDB and exports scored ideas through a stable SQLite contract; quota ledgers, 30-day retention, CI with a gitleaks scan. | Python, dbt, DuckDB, SQLite, GitHub Actions |
| [sql-data-warehouse-etl](https://github.com/benedetto597/sql-data-warehouse-etl) | Three warehouse builds from OLTP to reports: star and snowflake models, SSIS and Pentaho ETL, 10 business questions answered with drill-down reports. | SQL Server, Oracle PL/SQL, SSIS, Pentaho |
| [bscode-studio](https://github.com/benedetto597/bscode-studio) | FastAPI + HTMX service that turns scored ideas into bilingual short videos: serial render job queue, retrying publisher loop to the YouTube Data API, Alembic migrations and architecture decision records. | Python, FastAPI, SQLAlchemy, Alembic, HTMX |
| [organizador-de-archivos](https://github.com/benedetto597/organizador-de-archivos) | Safe-by-default CLI: plans every move in a CSV before touching files, detects byte- and pixel-level duplicates, quarantines instead of deleting. Measured on 57,701 files / 280 GB; 213 tests. | Python, Pillow |
| [SpringBoot-ProductByDepartment](https://github.com/benedetto597/SpringBoot-ProductByDepartment) | Layered Spring Boot web app with login, encrypted passwords, category and product CRUD and JSON endpoints. | Java, Spring Boot, Spring Security, MySQL, Vue |
| [raffle-manager-tickets](https://github.com/benedetto597/raffle-manager-tickets) | Live charity raffle: atomic ticket assignment, WhatsApp confirmation, PIN-protected admin panel, all data access through Postgres RPC functions. | JavaScript, Supabase, Vercel |
| [camera-rescue](https://github.com/benedetto597/camera-rescue) | Android app that diagnoses camera sensors on-device and routes around a failed module; signed APKs released by GitHub Actions. | Java, Android Camera2, GitHub Actions |
| [bscode-gift-kit](https://github.com/benedetto597/bscode-gift-kit) | Self-hostable Christmas gift page (snow globe, tree of memories, letter): validated JSON config, Spanish/English, tests and GitHub Pages deploy through Actions. | Preact, Node, GitHub Actions |

## BSCode

[BSCode](https://www.youtube.com/@bscode9711) is relaunching in 2026 with animated explainers on data engineering, backend and algorithms (Spanish, with English subtitles). Each new video will link to its code on this profile.
