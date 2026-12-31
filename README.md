<img src="assets/banner.svg" width="100%" alt="Edgar Benedetto, data engineer and backend developer. Records flow from S3, SQL and APIs through bronze, silver and gold layers into Power BI and APIs.">

[![LinkedIn: Edgar Benedetto](https://img.shields.io/badge/LinkedIn-Edgar_Benedetto-0A66C2?logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgZmlsbD0id2hpdGUiPjxwYXRoIGQ9Ik0yMC40NDcgMjAuNDUyaC0zLjU1NHYtNS41NjljMC0xLjMyOC0uMDI3LTMuMDM3LTEuODUyLTMuMDM3LTEuODUzIDAtMi4xMzYgMS40NDUtMi4xMzYgMi45Mzl2NS42NjdIOS4zNTFWOWgzLjQxNHYxLjU2MWguMDQ2Yy40NzctLjkgMS42MzctMS44NSAzLjM3LTEuODUgMy42MDEgMCA0LjI2NyAyLjM3IDQuMjY3IDUuNDU1djYuMjg2ek01LjMzNyA3LjQzM2EyLjA2MiAyLjA2MiAwIDEgMSAwLTQuMTI1IDIuMDYyIDIuMDYyIDAgMCAxIDAgNC4xMjV6TTcuMTE5IDIwLjQ1MkgzLjU1NVY5aDMuNTY0djExLjQ1MnpNMjIuMjI1IDBIMS43NzFDLjc5MiAwIDAgLjc3NCAwIDEuNzI5djIwLjU0MkMwIDIzLjIyNy43OTIgMjQgMS43NzEgMjRoMjAuNDUxQzIzLjIgMjQgMjQgMjMuMjI3IDI0IDIyLjI3MVYxLjcyOUMyNCAuNzc0IDIzLjIgMCAyMi4yMjIgMGguMDAzeiIvPjwvc3ZnPg==)](https://www.linkedin.com/in/edgar-josu%C3%A9-benedetto-godoy-5b35b695/)
[![YouTube: BSCode](https://img.shields.io/badge/YouTube-BSCode-FF0000?logo=youtube&logoColor=white)](https://www.youtube.com/@bscodedev)
![Open to remote roles](https://img.shields.io/badge/Open_to-remote_roles-2EA44F)
![Based in Honduras, UTC−6](https://img.shields.io/badge/Honduras-UTC%E2%88%926-4D6F86)

I build data platforms and backend services for banking and pharmaceutical retail. My most recent work ran on Microsoft Fabric, PySpark, Delta Lake, Airflow, Python/FastAPI and Power BI for a regional BI team covering 9 countries.

I work in Spanish (native) and English (B2/C1). I use AI coding agents (Claude Code, Codex, Gemini) every day, always behind tests and review gates.

**Looking for:** remote Data Engineer or Backend roles. The fastest way to reach me is [LinkedIn](https://www.linkedin.com/in/edgar-josu%C3%A9-benedetto-godoy-5b35b695/).

## Selected results

<table>
  <tr>
    <td width="25%" valign="top">
      <h3>~60% faster</h3>
      Regional sales pipeline cut from 47–62 min to 17–25 min, so 9 countries had sales in Power BI before 8–9 a.m.
    </td>
    <td width="25%" valign="top">
      <h3>55–70% faster</h3>
      Inventory history rebuilt as daily Delta snapshots: from up to 2 h 30 min down to about 45 min.
    </td>
    <td width="25%" valign="top">
      <h3>30-min refresh</h3>
      Near-real-time sales: Airflow to Fabric gold in about 3 min, served to Power BI and 4 FastAPI endpoints.
    </td>
    <td width="25%" valign="top">
      <h3>&lt;5-min rollback</h3>
      Zero-downtime releases and rollback plans for Spring Boot online-banking microservices.
    </td>
  </tr>
</table>

## Featured projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://multi-source-orders-etl.pages.dev"><img src="https://raw.githubusercontent.com/benedetto597/multi-source-orders-etl/main/docs/assets/demo.jpg" alt="Demo report of the multi-source orders ETL with run summary KPIs"></a>
      <h3><a href="https://github.com/benedetto597/multi-source-orders-etl">multi-source-orders-etl</a></h3>
      <p>Python ETL that merges a legacy SQL source with schema drift and monthly CSV drops into one deduplicated, validated table. Full refresh or incremental watermark + upsert, quarantine for bad rows, CI on synthetic data.</p>
      <p><code>Python</code> <code>Pandas</code> <code>SQLAlchemy</code> <code>SQLite</code> <code>GitHub Actions</code></p>
      <p><a href="https://multi-source-orders-etl.pages.dev"><b>Live demo</b></a> &nbsp;|&nbsp; <a href="https://github.com/benedetto597/multi-source-orders-etl">Code</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://bscode-trend-radar.pages.dev"><img src="https://raw.githubusercontent.com/benedetto597/bscode-trend-radar/main/docs/assets/demo.jpg" alt="Weekly trend radar report with scored content ideas"></a>
      <h3><a href="https://github.com/benedetto597/bscode-trend-radar">bscode-trend-radar</a></h3>
      <p>Medallion warehouse that lands YouTube, GitHub, TikTok and Instagram signals in bronze, models them with tested dbt SQL on DuckDB and publishes scored weekly ideas to a stable SQLite contract. Quota ledgers, 30-day retention purge, gitleaks in CI.</p>
      <p><code>Python</code> <code>dbt</code> <code>DuckDB</code> <code>SQLite</code> <code>GitHub Actions</code></p>
      <p><a href="https://bscode-trend-radar.pages.dev"><b>Live demo</b></a> &nbsp;|&nbsp; <a href="https://github.com/benedetto597/bscode-trend-radar">Code</a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://producthub-demo.onrender.com"><img src="https://raw.githubusercontent.com/benedetto597/SpringBoot-ProductByDepartment/main/docs/assets/demo.jpg" alt="ProductHub products page with sample data"></a>
      <h3><a href="https://github.com/benedetto597/SpringBoot-ProductByDepartment">ProductHub</a></h3>
      <p>Catalog app with a Spring Boot REST API, JWT cookie auth with role-based access, Spring Data JPA on PostgreSQL and a Vue 2 UI. Built as a 2022 assessment, modernized in 2026 into one Docker image tuned for 512 MB containers.</p>
      <p><code>Java 17</code> <code>Spring Boot</code> <code>Spring Security</code> <code>PostgreSQL</code> <code>Docker</code></p>
      <p><a href="https://producthub-demo.onrender.com"><b>Live demo</b></a> &nbsp;|&nbsp; <a href="https://github.com/benedetto597/SpringBoot-ProductByDepartment">Code</a><br><sub>The free instance sleeps; the first load can take about 40 seconds.</sub></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/benedetto597/bscode-studio"><img src="assets/bscode-studio-demo.gif" alt="BSCode Studio mobile panel: adding an idea, previewing a video and approving bilingual texts"></a>
      <h3><a href="https://github.com/benedetto597/bscode-studio">bscode-studio</a></h3>
      <p>Self-hosted FastAPI + HTMX service that turns programming topics into bilingual short videos: validated LLM storyboards, Manim renders, a mobile approval panel and scheduled publishing through the YouTube and Meta APIs.</p>
      <p><code>Python</code> <code>FastAPI</code> <code>HTMX</code> <code>SQLAlchemy</code> <code>Alembic</code></p>
      <p><a href="https://github.com/benedetto597/bscode-studio"><b>Code</b></a></p>
    </td>
  </tr>
</table>

### More projects

| Project | What it is | Stack | Links |
|---|---|---|---|
| **claude-gemini-mcp** | MCP server where Claude Code designs and reviews while Gemini (Antigravity CLI) implements in isolated git worktrees, gated by command-based acceptance criteria. | Python, FastMCP | [Code](https://github.com/benedetto597/claude-gemini-mcp) |
| **sql-data-warehouse-etl** | Three warehouses from OLTP to reports: star and snowflake models, SSIS and Pentaho ETL, PL/SQL packages and 10 business questions with drill-down reports. | SQL Server, Oracle, SSIS, Pentaho | [Code](https://github.com/benedetto597/sql-data-warehouse-etl) |
| **organizador-de-archivos** | Safe-by-default CLI that plans every move in a CSV first, finds byte- and pixel-level duplicates and quarantines instead of deleting. Measured on 57,701 files / 280 GB; 213 tests. | Python, Pillow | [Code](https://github.com/benedetto597/organizador-de-archivos) |
| **raffle-manager-tickets** | Live charity raffle with atomic ticket assignment, WhatsApp confirmation and a PIN-protected admin panel; all data access goes through Postgres RPC functions. | JavaScript, Supabase, Vercel | [Demo](https://raffle-manager-tickets.vercel.app) · [Code](https://github.com/benedetto597/raffle-manager-tickets) |
| **React_TodosApp_WeatherApp** | Todo and weather apps with a React + Redux frontend and a NestJS + TypeORM + PostgreSQL backend. | TypeScript, React, NestJS | [Demo](https://todos-nest-demo.vercel.app) · [Code](https://github.com/benedetto597/React_TodosApp_WeatherApp) |
| **React_Chart_Nest_JS** | Product catalog dashboard with React, Redux Toolkit and Chart.js on a NestJS API. | TypeScript, React, NestJS | [Demo](https://chart-nest-demo.vercel.app) · [Code](https://github.com/benedetto597/React_Chart_Nest_JS) |

<details>
<summary><b>Side projects and coursework</b></summary>
<br>

| Project | What it is | Stack | Links |
|---|---|---|---|
| **camera-rescue** | Android app that diagnoses camera sensors on-device and routes around a failed module; signed APKs released by GitHub Actions. | Java, Android Camera2 | [Code](https://github.com/benedetto597/camera-rescue) |
| **amlogic-projector-tuner** | Desktop tray app and CLI that cut HDMI input lag on Amlogic Android TV projectors over secure ADB wireless debugging. | Python, ADB | [Code](https://github.com/benedetto597/amlogic-projector-tuner) |
| **bscode-gift-kit** | Self-hostable Christmas gift page with validated JSON config, Spanish/English support, tests and GitHub Pages deploys. | TypeScript, Preact, Vite | [Demo](https://benedetto597.github.io/bscode-gift-kit/) · [Code](https://github.com/benedetto597/bscode-gift-kit) |
| **Rendering_Raycasting** | Pseudo-3D raycasting renderer that runs in the browser. | JavaScript, p5.js | [Demo](https://rendering-raycasting.vercel.app) · [Code](https://github.com/benedetto597/Rendering_Raycasting) |
| **IS412 Operating Systems I** | Process scheduling simulator (UNAH, 2020). | JavaScript, PHP | [Demo](https://is412-process-scheduler.vercel.app) · [Code](https://github.com/benedetto597/IS412-1900-Sistemas-Operativos-I) |

</details>

## Experience

### Data Engineer at Grupo 3C Honduras / Droguería Proconsumo (Farmacias del Ahorro)
<sub>Feb–Nov 2026</sub>

Regional BI team of 23 people handling sales and inventory data from 9 countries (Central America, Mexico, Brazil and Chile).

```text
S3 (Parquet) → Airflow → Fabric medallion (bronze → silver → gold, per country)
             → Fabric Warehouse → Power BI (Direct Lake) and APIs
```

- **Regional sales pipeline.** It was the largest consumer of the F16 capacity. I split it into 5 layer-based notebooks with PySpark tuning (shuffle partitions, broadcast joins, repartition/coalesce, V-Order) and Delta maintenance (OPTIMIZE with Z-Order, VACUUM). Runtime dropped from 47–62 min to 17–25 min, the capacity stopped saturating and sales for 9 countries were in Power BI before 8–9 a.m.
- **Inventory history as daily snapshots.** Replaced a daily full re-read of a 10–15+ GB history with Delta snapshots in 5 notebooks, plus a PySpark QA notebook (counts, nulls, duplicates, field values) reconciled against source and production. Runtime dropped from 1 h 40 min–2 h 30 min to about 45 min.
- **Source explorer for Airflow.** Python package where a new source (MySQL, PostgreSQL, SQL Server, REST APIs) is configured in JSON and lands as a Delta table in one step, with engine detection, schema inference and a full, incremental or differential load recommendation. Used to onboard the MDM and near-real-time sales sources.
- **Near-real-time sales.** Airflow DAG every 30 min: incremental extraction, Fabric notebooks to gold in about 3 min, Fabric Warehouse, then Power BI and 4 FastAPI endpoints, with Airflow and Fabric email alerts. Managers of 10–30 pharmacies see sales against target during the day.
- **BI Portal (owner).** React, NestJS and PostgreSQL app for 50–250 users (targets, sales reps, drivers). Fixed Excel bulk loads, user updates and the role model, and added CI/CD.
- **Team tooling.** Dockerized Airflow for local DAG testing, team libraries packaged as a wheel in Fabric Environments, and an MVP Claude Code / Codex plugin with 5 data engineering skills that standardizes notebooks by layer and environment.

### Backend Developer at INFATLAN / Banco Atlántida
<sub>Oct–Nov 2025</sub>

- Built REST APIs with FastAPI and Pydantic and modeled financial data with SQLAlchemy and Alembic migrations on MySQL.

### Programmer Analyst and Secure Code Project Lead at BAC Latam
<sub>2022–2025</sub>

- Built Java Spring Boot microservices for online banking that decoupled legacy Struts/EJB/RMI components over DB2/AS400 data (DAO/DTO).
- Led secure coding (Spring Security, BCrypt, RBAC, OWASP) with zero-downtime releases and rollback plans under 5 minutes.
- Built Power BI dashboards on microservice telemetry (Azure Application Insights, AWS CloudWatch via boto3) to track P95/P99 latency.

### Collections Systems Admin and Jr. Automation Engineer at Banco Ficohsa
<sub>2021–2022</sub>

- Built a Pandas ETL for tens of thousands of legal collection records, turning hours of manual work into minutes with 0% load errors.
- Wrote T-SQL over multi-million-row databases and delivered executive Power BI reporting.

## Tech stack

<p>
  <img src="https://skillicons.dev/icons?i=python,fastapi,postgres,mysql,sqlite,java,spring,nestjs,ts,react,docker,azure,aws,githubactions,git,linux&perline=16" alt="Python, FastAPI, PostgreSQL, MySQL, SQLite, Java, Spring, NestJS, TypeScript, React, Docker, Azure, AWS, GitHub Actions, Git, Linux">
</p>

| Area | Tools |
|---|---|
| Data | Python, PySpark, Spark SQL, Pandas, SQL (T-SQL, PL/SQL, PostgreSQL, MySQL), Delta Lake, dbt, DuckDB, Apache Airflow, Power BI (DAX, Direct Lake, RLS), SSIS, Pentaho |
| Backend | FastAPI, Pydantic, SQLAlchemy, Alembic, Java Spring Boot, Spring Security, NestJS, REST APIs, Pytest |
| Cloud | Microsoft Fabric (Lakehouse, Warehouse, Data Pipelines, notebooks, Environments, deployment pipelines, OneLake), Azure (ADLS Gen2, Key Vault, Application Insights), AWS (S3, CloudWatch), Docker |
| Frontend | React, Preact, HTMX, JavaScript |
| AI tooling | Claude Code, Codex, Gemini (Antigravity CLI), MCP servers |
| Practices | Medallion / lakehouse and dimensional modeling, data quality checks and reconciliation, CI/CD, Git Flow, Scrum, secure coding (OWASP) |

## How I use AI in engineering

- Claude Code is my daily driver for specs, TDD, code review and scheduled automations.
- [claude-gemini-mcp](https://github.com/benedetto597/claude-gemini-mcp) lets Claude Code act as architect and Gemini as worker, with a review loop that only accepts work that passes its acceptance commands.
- I built a data engineering plugin for Claude Code and Codex (MVP, 5 skills) to standardize Fabric notebook development.
- [bscode-studio](https://github.com/benedetto597/bscode-studio) and [bscode-trend-radar](https://github.com/benedetto597/bscode-trend-radar) use LLM authors with validation and human approval before anything is published.

## BSCode

[BSCode](https://www.youtube.com/@bscodedev) is my YouTube channel: short animated explainers on data, backend, algorithms and AI, in Spanish. Latest uploads:

<!-- BSCODE:START -->
<a href="https://www.youtube.com/shorts/r7e7QCK0n5Y" title="¿Cómo funciona la IA gratis? Pesos abiertos en GitHub en 60 s"><img src="https://i.ytimg.com/vi/r7e7QCK0n5Y/mqdefault.jpg" width="32%" alt="¿Cómo funciona la IA gratis? Pesos abiertos en GitHub en 60 s"></a>
<a href="https://www.youtube.com/shorts/jP3mUsLCAw8" title="RAG o GraphRAG: cuál usar con tus datos"><img src="https://i.ytimg.com/vi/jP3mUsLCAw8/mqdefault.jpg" width="32%" alt="RAG o GraphRAG: cuál usar con tus datos"></a>
<a href="https://www.youtube.com/shorts/4b1crZBr3Sk" title="¿Cómo funciona la inteligencia artificial? Explicado en 60 segundos"><img src="https://i.ytimg.com/vi/4b1crZBr3Sk/mqdefault.jpg" width="32%" alt="¿Cómo funciona la inteligencia artificial? Explicado en 60 segundos"></a>
<!-- BSCODE:END -->
