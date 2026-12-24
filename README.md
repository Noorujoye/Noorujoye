<div align="center">

<a href="https://github.com/Noorujoye">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=24&duration=3000&pause=1000&color=38BDF8&center=true&vCenter=true&width=720&lines=Hi%2C+I'm+Noorain+Warsi+%F0%9F%91%8B;Java+21+%26+Spring+Boot+Backend+Engineer;Distributed+Batch+Systems+%E2%80%A2+PostgreSQL+%E2%80%A2+Redis;300%2B+LeetCode+%E2%80%A2+Open+to+Backend+%2F+SWE+Internships" alt="Typing SVG" />
</a>

<br/>

<!-- COORDINATES & LIVE TELEMETRY -->
<a href="https://www.openstreetmap.org/?mlat=22.7196&mlon=75.8577#map=12/22.7196/75.8577"><img src="https://img.shields.io/badge/Coords-22.7196%C2%B0%20N%2C%2075.8577%C2%B0%20E-0F172A?style=flat-square&logo=openstreetmap&logoColor=38BDF8" alt="Indore Coordinates" /></a>
<img src="https://img.shields.io/badge/Location-Indore%2C%20IN%20(IST%20UTC%2B5%3A30)-0F172A?style=flat-square&logo=googlemaps&logoColor=22C55E" alt="Location and Timezone" />
<!-- LEETCODE_BADGE:START -->
<a href="https://leetcode.com/Noorain_Warsi"><img src="https://img.shields.io/badge/LeetCode-300%20Solved-FFA116?style=flat-square&logo=leetcode&logoColor=black" alt="LeetCode Solved" /></a>
<!-- LEETCODE_BADGE:END -->
<!-- REPOS_BADGE:START -->
<img src="https://img.shields.io/badge/Public%20Repos-20-2563EB?style=flat-square&logo=github&logoColor=white" alt="Public Repositories" />
<!-- REPOS_BADGE:END -->

<br/><br/>

<a href="https://www.linkedin.com/in/noorainwarsi/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
<a href="mailto:joyenooru@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email" /></a>
<a href="https://leetcode.com/Noorain_Warsi"><img src="https://img.shields.io/badge/LeetCode-FFA116?style=for-the-badge&logo=leetcode&logoColor=black" alt="LeetCode" /></a>
<a href="https://github.com/Noorujoye/Automated-Payroll-Processing-System"><img src="https://img.shields.io/badge/Flagship_Project-111827?style=for-the-badge&logo=spring&logoColor=6DB33F" alt="Flagship Project" /></a>

</div>

---

## About Me

- Final-year **B.Tech Computer Science & Engineering** student (RGPV, 2027) in **Indore, India** (`22.7196° N, 75.8577° E`).
- Backend-focused engineer building **fault-tolerant, high-throughput systems** where consistency, role boundaries, and recovery guarantees matter.
- Shipped full-stack production apps using **Java 21, Spring Boot, PostgreSQL, Redis, Docker, GitHub Actions, and Microsoft Azure**.
- Actively solving algorithmic problems on **LeetCode** and contributing around **Apache Fineract / Mifos** open-source financial ecosystems.

---

## Experience

**Java Backend Developer Intern · Indore Municipal Corporation (IMC)** *(Dec 2025 – Jan 2026)*
- Engineered a **3-stage invoice approval workflow** (`Creator -> Verifier -> Approver`) with strict server-side state-transition enforcement and audit logging.
- Built stateless **JWT authentication** (15-min access + 7-day refresh tokens) with BCrypt hashing, automatic GST (`9% CGST + 9% SGST`), and multipart document uploads.

**Backend Developer Intern · TruckHai** *(Jan 2026 – Feb 2026 · Remote)*
- Diagnosed cross-service REST API integration failures by tracing JSON serialization mismatches in Postman across microservices.
- Standardized API error payloads and collaborated in Agile/Scrum sprints.

---

## Featured Engineering Projects

### 1. [Automated Payroll Processing Engine](https://github.com/Noorujoye/Automated-Payroll-Processing-System)
`Java 21` `Spring Boot 4` `PostgreSQL 16` `Redis 7` `React 19` `Docker` `GitHub Actions` `Azure VM`

Production-oriented asynchronous batch engine capable of ingesting and validating large employee payroll CSVs with real-time progress telemetry.
- **Single-Pass Streaming & Deduplication:** Computes SHA-256 digests while streaming CSV uploads to disk to reject duplicate runs with zero memory spikes.
- **Batched Persistence & Crash Recovery:** Commits valid rows in `250`-row PostgreSQL JDBC batches, isolates bad rows for error-report downloads, supports cooperative run cancellation, and recovers interrupted jobs safely on startup.
- **Security & Live Ops:** Stateless JWT RBAC (`HR_ADMIN` / `FINANCE_VIEWER`), database-locked **Maker–Checker** peer approval, Redis summary caching, live SSE progress streams, and `35` Testcontainers/unit tests running in GitHub Actions CI + Dockerized Azure VM deployment.

### 2. [CareerX-AI](https://github.com/Noorujoye/CareerX-AI) & [Help Assistant Agent](https://github.com/Noorujoye/Help-Assistant-Agent)
`JavaScript` `Python` `LLMs` `REST APIs`

AI-powered career workflow and modular conversational assistants covering resume analysis, job matching, and formatted multi-provider response pipelines.

### 3. Enterprise & Open-Source Work
- **IMC Vendor Management & Invoice Portal** *(Private Municipal Engagement)*: 8-entity PostgreSQL schema on Azure, dual-language React UI (English/Hindi), Brevo SMTP alerts, and `42` QA test scenarios.
- **[Apache Fineract](https://github.com/Noorujoye/fineract) & [Mifos Reporting Plugin](https://github.com/Noorujoye/mifos-reporting-plugin)**: Core banking and reporting module exploration for GSoC readiness.

---

## Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=java,spring,postgres,redis,docker,azure,react,vite,tailwind,git,github,githubactions,maven,postman&perline=7" alt="Tech Stack" />
</p>

`Java 21` · `Spring Boot 4` · `Spring Security` · `Hibernate / JDBC Batching` · `PostgreSQL` · `Redis` · `Docker Compose` · `Nginx` · `GitHub Actions` · `Testcontainers` · `React` · `TypeScript` · `Azure`

---

## Live LeetCode Progress *(Auto-Synced)*

<!-- LEETCODE:START -->
| Metric | Value | Breakdown |
| :--- | :--- | :--- |
| **Total Solved** | **300** | `Easy: 140` · `Medium: 139` · `Hard: 21` |
| **Profile** | [@Noorain_Warsi](https://leetcode.com/Noorain_Warsi) | Solutions Repo: [LeetCode_Solutions](https://github.com/Noorujoye/LeetCode_Solutions) |

**Recently Solved on LeetCode:**
- [Replace Elements in an Array](https://leetcode.com/problems/replace-elements-in-an-array/)
- [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/)
- [Substring with Concatenation of All Words](https://leetcode.com/problems/substring-with-concatenation-of-all-words/)
<!-- LEETCODE:END -->

<p align="center">
  <a href="https://leetcode.com/Noorain_Warsi">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://leetcard.jacoblin.cool/Noorain_Warsi?theme=dark&font=Inter&ext=heatmap" />
      <img alt="LeetCode Stats" src="https://leetcard.jacoblin.cool/Noorain_Warsi?theme=light&font=Inter&ext=heatmap" />
    </picture>
  </a>
</p>

---

## Live GitHub Telemetry & Activity

<!-- GITHUB:START -->
**Recent Active Repositories** *(Auto-updated in IST)*:
- [Automated-Payroll-Processing-System](https://github.com/Noorujoye/Automated-Payroll-Processing-System) (`Java`) — Fault-tolerant asynchronous payroll batch processing engine
- [LeetCode_Solutions](https://github.com/Noorujoye/LeetCode_Solutions) (`Java`) — Topic-wise DSA & LeetCode Java implementations
- [CareerX-AI](https://github.com/Noorujoye/CareerX-AI) (`JavaScript`) — AI-powered career assistant
<!-- GITHUB:END -->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=Noorujoye&theme=github_dark" />
    <img alt="GitHub Profile Summary" src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=Noorujoye&theme=default" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=Noorujoye&theme=github_dark" />
    <img height="165" alt="Repos Per Language" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=Noorujoye&theme=default" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=Noorujoye&theme=github_dark&utcOffset=5.5" />
    <img height="165" alt="Productive Time IST" src="https://github-profile-summary-cards.vercel.app/api/cards/productive-time?username=Noorujoye&theme=default&utcOffset=5.5" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://github-readme-stats.vercel.app/api?username=Noorujoye&show_icons=true&hide_border=true&theme=github_dark&bg_color=00000000" />
    <img height="165" alt="GitHub Stats" src="https://github-readme-stats.vercel.app/api?username=Noorujoye&show_icons=true&hide_border=true&theme=default&bg_color=00000000" />
  </picture>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://streak-stats.demolab.com?user=Noorujoye&theme=github-dark-blue&hide_border=true&background=00000000" />
    <img height="165" alt="GitHub Streak" src="https://streak-stats.demolab.com?user=Noorujoye&theme=default&hide_border=true&background=00000000" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Noorujoye/Noorujoye/output/github-contribution-grid-snake-dark.svg" />
    <img alt="Contribution Snake" src="https://raw.githubusercontent.com/Noorujoye/Noorujoye/output/github-contribution-grid-snake.svg" />
  </picture>
</p>

---

<p align="center">
  Open to Backend / Software Engineering internships & full-time roles · <a href="mailto:joyenooru@gmail.com">joyenooru@gmail.com</a>
</p>