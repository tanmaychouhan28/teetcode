<div align="center">

<br/>

```text
  ████████╗███████╗███████╗████████╗ ██████╗ ██████╗ ██████╗ ███████╗
  ╚══██╔══╝██╔════╝██╔════╝╚══██╔══╝██╔════╝██╔═══██╗██╔══██╗██╔════╝
     ██║   █████╗  █████╗     ██║   ██║     ██║   ██║██║  ██║█████╗  
     ██║   ██╔══╝  ██╔══╝     ██║   ██║     ██║   ██║██║  ██║██╔══╝  
     ██║   ███████╗███████╗   ██║   ╚██████╗╚██████╔╝██████╔╝███████╗
     ╚═╝   ╚══════╝╚══════╝   ╚═╝    ╚═════╝ ╚═════╝ ╚═════╝ ╚══════╝
```

### *Precision Interview Prep · Curated Tracks · Instant Complexity Benchmarking*

<br/>

[![Live Website](https://img.shields.io/badge/Live%20Website-teetcode--web.onrender.com-2CBB5D?style=for-the-badge&logo=render&logoColor=white)](https://teetcode-web.onrender.com)
[![Curated by Tanmay Chouhan](https://img.shields.io/badge/Curated%20by-Tanmay%20Chouhan-FFA116?style=for-the-badge&logo=github&logoColor=black)](https://github.com/tanmaychouhan28)
[![Problems](https://img.shields.io/badge/Problems-140%2B%20Verified-00B8A3?style=for-the-badge)](#company-tracks)
[![Languages](https://img.shields.io/badge/Languages-Python%203%20%7C%20C%2B%2B%20%7C%20Java-2CBB5D?style=for-the-badge)](#-platform-highlights)
[![React 19](https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react&logoColor=black)](https://react.dev)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)

<br/>

[🔗 Links](#-links) •
[✨ Curator's Note](#-curators-note--personal-perspective-by-tanmay-chouhan) •
[🚀 Highlights](#-platform-highlights) •
[🏢 Company Tracks](#-company-tracks) •
[🏗️ Architecture](#%EF%B8%8F-system-architecture) •
[⚡ Quickstart](#-quickstart)

---

</div>

## 🔗 Links

| Resource | URL |
| :--- | :--- |
| 🌐 **Live Website** | https://teetcode-web.onrender.com |
| ⚡ **Backend API Health** | https://teetcode.onrender.com/api/health |
| 📦 **GitHub Repository** | https://github.com/tanmaychouhan28/teetcode |

---

## ✨ Curator's Note — Personal Perspective by Tanmay Chouhan

> [!IMPORTANT]
> **An Opinionated Blueprint, Not a Random Dump**
>
> Every single question inside **TeetCode** is hand-picked and reflects the **personal opinion and interview philosophy of Tanmay Chouhan**.
>
> Rather than overwhelming you with thousands of repetitive, low-signal problems, this collection is a deliberate, high-conviction selection of **140+ problems** across **Amazon, Microsoft, Google, Atlassian, Goldman Sachs, and Adobe** — chosen to sharpen pattern recognition, edge-case discipline, and complexity intuition.
>
> *Solve less. Understand deeper. Benchmark every submission against the optimal bound.*
> — **Tanmay Chouhan**

---

## 🚀 Platform Highlights

<table>
<tr>
<td width="50%" valign="top">

### 🏢 6 Company-Targeted Tracks
- Dedicated tracks for **Amazon**, **Microsoft**, **Google**, **Atlassian**, **Goldman Sachs**, and **Adobe**
- Dynamic company-themed workspace accents & difficulty breakdowns
- Cross-company deduplicated progress tracking

</td>
<td width="50%" valign="top">

### 💻 Sandboxed Code Execution
- **Python 3** (AST-validated sandbox), **C++ (GCC C++14)**, and **Java**
- Custom test case runner + full public & hidden test suite verification
- Support for in-place mutations, linked lists, trees, graphs, and class-design problems

</td>
</tr>
<tr>
<td width="50%" valign="top">

### ⏱️ Auto-Submissions & Complexity Engine
- Automatically opens the **Submissions** view right after submitting
- Computes your code's **Time & Space Complexity** on every submission
- Side-by-side comparison against the **Best Possible Complexity** with an `Optimal` / `Can Be Optimized` badge

</td>
<td width="50%" valign="top">

### 🔐 Private Accounts & Backend Persistence
- Private user IDs with **bcrypt** password hashing and **JWT** auth
- Personal IDs are never exposed publicly — only `tanmay` is available as a one-click public demo ID
- Full login/logout session history, streaks, submissions, and notes stored in **SQLite** (`dsa_coach.db`)

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 🔓 5-Tier Progressive Hints
- Unlock hints gradually from a subtle directional nudge to the full optimal approach
- Keeps you thinking before revealing the final complexity & walkthrough

</td>
<td width="50%" valign="top">

### 📊 Analytics & Personal Notes
- Track solved counts, accuracy, weekly velocity, and topic mastery
- Built-in personal notes workspace organized by topic and tags

</td>
</tr>
</table>

---

## 🏢 Company Tracks

<div align="center">

| Company | Signature Focus Areas |
| :--- | :--- |
| 🟠 **Amazon** | Sliding Window, Monotonic Stack, Trees, Graphs, Heaps & Design (`LRU Cache`, `MedianFinder`) |
| 🔵 **Microsoft** | Arrays, Linked Lists, Bit Manipulation, Permutations, Strings & Dynamic Programming |
| 🟢 **Google** | Backtracking, Graph Traversal, Matrix DP, Histograms & Hard Optimization |
| 🔷 **Atlassian** | Rate Limiters, Hit Counters, File Systems, Voting/Ranking & Shortest Paths |
| 🟡 **Goldman Sachs** | Math & Number Theory, Prefix Sums, Intervals, Probability DP & Subarray Optimization |
| 🔴 **Adobe** | Greedy, Matrix Traversal, String Transformations, Sorting & Palindromic DP |

</div>

---

## 🏗️ System Architecture

```mermaid
flowchart LR
    A["React 19 + Monaco IDE<br/>(Port 5173)"] -->|"/api/* (Vite Proxy)"| B["FastAPI + Security Middleware<br/>(Port 8000)"]
    B -->|"Auth & Sessions"| C["JWT + bcrypt + SQLite<br/>(dsa_coach.db)"]
    B -->|"Run / Submit"| D["Sandboxed Runner<br/>(Python AST / GCC C++14)"]
    D -->|"AST & Loop Analysis"| E["Complexity Engine<br/>(Your O(?) vs Best O(?))"]
```

> [!TIP]
> **Security by Default**: Strict CORS origin allowlisting, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, payload size limits, Python AST module/builtin blocking, and C++ restricted header/syscall filtering are all enforced out of the box.

---

## 🎨 Design System

<div align="center">

| Surface / Token | Hex | Purpose |
| :--- | :---: | :--- |
| **Canvas** | `#121212` / `#1A1A1A` | Distraction-free dark IDE canvas |
| **Elevated Card** | `#1E1E1E` / `#262626` | Panels, cards & editor chrome |
| **Brand Accent** | `#FFA116` | Highlights, focus rings & Medium badge |
| **Optimal / Easy** | `#00B8A3` | Emerald indicator for optimal complexity & Easy |
| **Alert / Hard** | `#FF375F` | Crimson indicator for errors & Hard |
| **Submit Action** | `#2CBB5D` | Primary submission action |

</div>

---

## 🛠️ Tech Stack

```text
Frontend                               Backend
──────────────────────────────────     ──────────────────────────────────
• React 19 + TypeScript 6              • FastAPI + Uvicorn (Python 3.13)
• Vite 8 + Tailwind CSS v4             • SQLAlchemy ORM + SQLite
• Monaco Editor (@monaco-editor/react) • JWT (python-jose) + bcrypt
• Lucide React Icons                   • Python AST & GCC C++14 Runner
```

---

## ⚡ Quickstart

### 1️⃣ Start the Backend (`http://127.0.0.1:8000`)

```bash
pip install -r backend/requirements.txt
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

### 2️⃣ Start the Frontend (`http://127.0.0.1:5173`)

```bash
cd frontend
npm install
npm run dev
```

### 3️⃣ Run Verification Suites

```bash
# Verify all 140 curated problems
python test_all_problems.py

# Verify Python & C++ execution + security checks
python test_runner_validation.py
```

---

## 📁 Project Structure

```text
TeetCode/
├── backend/
│   ├── main.py                  # FastAPI app, CORS & security headers
│   ├── database.py              # SQLAlchemy engine & session lifecycle
│   ├── models.py                # User, Problem, Submission, Note, LoginEvent
│   ├── schemas.py               # Validated Pydantic schemas & payload limits
│   ├── auth.py                  # JWT & bcrypt authentication
│   ├── runner.py                # Sandboxed Python runner & output matcher
│   ├── cpp_runner.py            # GCC C++14 compiler, safety & test harness
│   ├── complexity.py            # Time & space complexity analyzer
│   ├── seed_data.py             # Idempotent 140-problem database seeder
│   ├── problems_*.py            # Curated problem sets per company
│   └── routes/                  # auth, problems, submissions, analytics, notes
│
├── frontend/
│   └── src/
│       ├── components/          # LoginPage, DashboardView, ProblemsView,
│       │                        # ProblemWorkspace, CodeEditor, ProgressView,
│       │                        # NotesView, SettingsView, Navbar, Sidebar
│       ├── context/             # AuthContext
│       ├── services/            # Typed API client (api.ts)
│       ├── utils/               # Company themes & session storage helpers
│       └── App.tsx              # Root router & layout
│
├── test_all_problems.py         # Full 140-problem verification suite
├── test_runner_validation.py    # Python & C++ runner + security tests
└── README.md
```

---

<div align="center">

<br/>

**Crafted with ❤️ and personal conviction by [Tanmay Chouhan](https://github.com/tanmaychouhan28)**

*"Don't just pass test cases — understand why the optimal solution is optimal."*

<br/>

[![Star on GitHub](https://img.shields.io/github/stars/tanmaychouhan28/TeetCode?style=social)](https://github.com/tanmaychouhan28/TeetCode)

<br/>

</div>
