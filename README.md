# Edgar Benedetto

**Data Engineer & Backend Developer** · Systems Engineer (UNAH) · Honduras (UTC−6) · Open to remote roles<br>
Spanish (native) · English (B2/C1)

I build data platforms and backend services for banking and pharmaceutical retail/distribution, most recently with Microsoft Fabric, PySpark, Delta Lake, Airflow, Python/FastAPI and Power BI.
I use AI coding agents (Claude Code, Codex, Gemini) daily with tests and review gates.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Edgar_Benedetto-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/edgar-josu%C3%A9-benedetto-godoy-5b35b695/)
[![YouTube](https://img.shields.io/badge/YouTube-BSCode-FF0000?logo=youtube&logoColor=white)](https://www.youtube.com/@bscode9711)

## Experience

### Grupo 3C Honduras / Droguería Proconsumo (Farmacias del Ahorro) · Data Engineer · Feb–Nov 2026

Regional BI team of 23 people handling sales and inventory data from 9 countries (Central America, Mexico, Brazil, Chile).<br>
Architecture: S3 (Parquet) → Airflow → Microsoft Fabric medallion (bronze → silver → gold per country) → Fabric Warehouse / SQL analytics endpoint → Power BI (Direct Lake) and APIs.

- **Regional sales pipeline.** It was the largest consumer of the F16 data engineering capacity. Split it into 5 layer-based notebooks with PySpark tuning (shuffle partitions, broadcast joins, repartition/coalesce, V-Order) and Delta maintenance (OPTIMIZE with Z-Order, VACUUM): runtime dropped from 47–62 min to 17–25 min (~60% less), capacity stopped saturating, and sales for 9 countries were ready in Power BI before 8–9 a.m.
- **Inventory history as daily snapshots.** Replaced a daily full re-read of a 10–15+ GB history with Delta snapshots from current inventory in 5 notebooks, including a PySpark QA notebook (counts, nulls, duplicates, field values) reconciled against source and production: runtime dropped from 1 h 40 min–2 h 30 min to ~45 min (55–70% less).
- **Source explorer for Airflow.** Built a Python package where a new source (MySQL, PostgreSQL, SQL Server, REST APIs) is configured in JSON and lands as a Delta table in one step, with engine detection, schema inference and a full / incremental / differential load recommendation; used to onboard the MDM and near-real-time sales sources.
- **Near-real-time sales.** Built an Airflow DAG running every 30 min (incremental extraction → Fabric notebooks to gold in ~3 min end to end → Fabric Warehouse → Power BI and 4 FastAPI endpoints, with Airflow and Fabric email alerts) so managers of 10–30 pharmacies see sales against target.
- **BI Portal (owner).** Owned a React, NestJS and PostgreSQL app for 50–250 users (targets, sales reps, drivers): fixed Excel bulk loads, user updates and the role model, and added CI/CD.
- **Team tooling.** Dockerized Airflow (Docker Compose, metadata DB, sample DAGs) for local DAG testing; packaged team libraries as a wheel in Fabric Environments; built an MVP Claude Code / Codex plugin with 5 data engineering skills to standardize notebooks by layer and environment.

### INFATLAN / Banco Atlántida · Backend Developer · Oct–Nov 2025

- Built REST APIs with FastAPI and Pydantic and modeled financial data with SQLAlchemy and Alembic migrations on MySQL.

### BAC Latam · Programmer Analyst / Secure Code Project Lead · 2022–2025

- Built Java Spring Boot microservices for online banking that decoupled legacy Struts/EJB/RMI components over DB2/AS400 data (DAO/DTO).
- Led secure coding (Spring Security, BCrypt, RBAC, OWASP) with zero-downtime releases and rollback plans under 5 minutes.
- Built Power BI dashboards on microservice telemetry (Azure Application Insights, AWS CloudWatch via boto3) to track P95/P99 latency.

### Banco Ficohsa · Collections Systems Admin / Jr. Automation Engineer · 2021–2022

- Built a Pandas ETL for tens of thousands of legal collection records, cutting processing from hours of manual work to minutes with 0% load errors.
- Wrote T-SQL over multi-million-row databases and delivered executive Power BI reporting.

## AI-assisted engineering

- Claude Code as daily driver for specs, TDD, code review and scheduled automations.
- [claude-gemini-mcp](https://github.com/benedetto597/claude-gemini-mcp): MCP server where Claude Code acts as architect and Gemini (Antigravity CLI) as worker in isolated git worktrees, gated by command-based acceptance criteria and a review loop.
- Data engineering plugin for Claude Code and Codex (MVP, 5 skills) to standardize Fabric notebook development.
- [bscode-studio](https://github.com/benedetto597/bscode-studio) and [bscode-trend-radar](https://github.com/benedetto597/bscode-trend-radar) use LLM authors with validation and human approval before anything is published.

## Stack

| Area | Tools |
|---|---|
| Data | Python, PySpark, Spark SQL, Pandas, SQL (T-SQL, PL/SQL, PostgreSQL, MySQL), Delta Lake, dbt, DuckDB, Apache Airflow, Power BI (DAX, Direct Lake, RLS), SSIS, Pentaho |
| Backend | FastAPI, Pydantic, SQLAlchemy, Alembic, Java Spring Boot, Spring Security, NestJS, REST APIs, Pytest |
| Frontend | React, Preact, HTMX, JavaScript |
| Cloud | Microsoft Fabric (Lakehouse, Warehouse, Data Pipelines, notebooks, Environments, deployment pipelines, OneLake), Azure (ADLS Gen2, Key Vault, Application Insights), AWS (S3, CloudWatch), Docker |
| AI tooling | Claude Code, Codex, Gemini (Antigravity CLI), MCP servers |
| Practices | Medallion / lakehouse and dimensional modeling, data quality checks and reconciliation, CI/CD, Git Flow, Scrum, secure coding (OWASP) |

## Featured projects

| Project | What it is | Stack | Links |
|---|---|---|---|
| **multi-source-orders-etl** | Python ETL that merges a legacy SQL source with schema drift and monthly CSV drops into one deduplicated, validated table; full refresh and incremental watermark + upsert, synthetic data, CI. | Python, Pandas, SQLAlchemy, SQLite | [GitHub](https://github.com/benedetto597/multi-source-orders-etl) |
| **bscode-trend-radar** | Medallion warehouse that ingests YouTube, GitHub and vidIQ data into bronze/silver/gold layers, models it with tested dbt SQL on DuckDB and exports scored ideas through a stable SQLite contract; quota ledgers, 30-day retention, CI with a gitleaks scan. | Python, dbt, DuckDB, SQLite, GitHub Actions | [GitHub](https://github.com/benedetto597/bscode-trend-radar) |
| **sql-data-warehouse-etl** | Three data warehouse builds from OLTP to reports: star and snowflake models, SSIS and Pentaho ETL, and 10 business questions answered with drill-down reports. | SQL Server, Oracle PL/SQL, SSIS, Pentaho | [GitHub](https://github.com/benedetto597/sql-data-warehouse-etl) |
| **raffle-manager-tickets** | Live charity raffle web app with atomic ticket assignment, WhatsApp confirmation, PIN-protected admin panel, and all data access through Postgres RPC functions. | JavaScript, Supabase, Vercel | [GitHub](https://github.com/benedetto597/raffle-manager-tickets) · [Live demo](https://raffle-manager-tickets.vercel.app) |
| **bscode-studio** | FastAPI + HTMX service that turns scored ideas into bilingual short videos: serial render job queue, retrying publisher loop to the YouTube Data API, Alembic migrations and architecture decision records. | Python, FastAPI, SQLAlchemy, Alembic, HTMX | [GitHub](https://github.com/benedetto597/bscode-studio) |
| **claude-gemini-mcp** | MCP server where Claude Code acts as architect and Gemini (Antigravity CLI) implements tasks in isolated git worktrees, gated by command-based acceptance criteria and a review loop. | Python, FastMCP, Git worktrees | [GitHub](https://github.com/benedetto597/claude-gemini-mcp) |
| **organizador-de-archivos** | Safe-by-default CLI that plans every move in a CSV before touching files, detects byte- and pixel-level duplicates, and quarantines instead of deleting. Measured on 57,701 files / 280 GB; 213 tests. | Python, Pillow | [GitHub](https://github.com/benedetto597/organizador-de-archivos) |
| **camera-rescue** | Android app that diagnoses camera sensors on-device and routes around a failed module; signed APKs released by GitHub Actions. | Java, Android Camera2, GitHub Actions | [GitHub](https://github.com/benedetto597/camera-rescue) |
| **amlogic-projector-tuner** | Desktop tray app + CLI that cuts HDMI input lag on Amlogic Android TV projectors over secure ADB wireless debugging. | Python, ADB | [GitHub](https://github.com/benedetto597/amlogic-projector-tuner) |
| **bscode-gift-kit** | Self-hostable Christmas gift page (snow globe, tree of memories, letter): validated JSON config, Spanish/English support, tests and GitHub Pages deploy through Actions. | TypeScript, Preact, Vite, GitHub Actions | [GitHub](https://github.com/benedetto597/bscode-gift-kit) · [Live demo](https://benedetto597.github.io/bscode-gift-kit/) |
| **Rendering_Raycasting** | Pseudo-3D raycasting renderer that runs in the browser. | JavaScript, p5.js, Vercel | [GitHub](https://github.com/benedetto597/Rendering_Raycasting) · [Live demo](https://rendering-raycasting.vercel.app) |

## BSCode

[BSCode](https://www.youtube.com/@bscode9711) is relaunching in 2026 with animated explainers on data engineering, backend and algorithms (Spanish, with English subtitles). Each new video will link to its code on this profile.
