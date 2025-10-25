# 🗺️ Yellow Pages Thailand API Wrapper - Navigation Guide

**Quick Reference for Navigating the Workspace**

---

## 📂 Root Directory

```
yp_th/
├── app/              → Application source code
├── tests/            → Test suites
├── docs/             → 📚 ALL DOCUMENTATION HERE
├── reports/          → Test results (JSON)
├── logs/             → Server logs
├── venv/             → Python virtual environment
├── requirements.txt  → Python dependencies
└── run.py           → ⚡ Run this to start the server!
```

---

## 🚀 Quick Start

```bash
# 1. Start the server
python run.py

# 2. View documentation
cat docs/INDEX.md

# 3. Quick start guide
cat docs/guides/QUICKSTART.md
```

---

## 📚 Documentation Location

**Everything is in `docs/` folder!**

```
docs/
├── INDEX.md                          # 📍 START HERE - Documentation index
├── README.md                         # Main project documentation
│
├── guides/                          # 📖 User Guides
│   ├── QUICKSTART.md                # Get started in 5 minutes
│   ├── PROJECT_STRUCTURE.md         # Detailed file structure
│   └── WORKSPACE_OVERVIEW.md        # How workspace is organized
│
├── api-research/                    # 🔍 API Research
│   └── yellowpages-api-findings.md  # Original API discovery
│
└── test-reports/                    # 📊 Test Reports
    ├── API_TEST_REPORT.md           # Comprehensive test report
    ├── TESTING_SUMMARY.md           # Complete testing summary
    └── test_report_*.md             # Generated reports
```

---

## 🎯 I Want To...

| Goal | Location |
|------|----------|
| **Start the server** | `python run.py` |
| **Read documentation** | `docs/INDEX.md` |
| **Quick start** | `docs/guides/QUICKSTART.md` |
| **Understand structure** | `docs/guides/PROJECT_STRUCTURE.md` |
| **View test results** | `docs/test-reports/` |
| **Learn about the API** | `docs/api-research/yellowpages-api-findings.md` |
| **Run tests** | `python tests/test_api.py` |
| **View logs** | `tail -f logs/api_server.log` |
| **API documentation** | http://localhost:8000/docs (when running) |

---

## 📖 Documentation Flow

**For New Users:**
1. Start → `docs/guides/QUICKSTART.md`
2. Then → `docs/README.md`
3. Details → `docs/guides/PROJECT_STRUCTURE.md`

**For Developers:**
1. Structure → `docs/guides/PROJECT_STRUCTURE.md`
2. API Research → `docs/api-research/yellowpages-api-findings.md`
3. Tests → `docs/test-reports/`

---

## 🔍 Finding Things

### Code Files
- **Main app**: `app/main.py`
- **Models**: `app/models.py`
- **Config**: `app/config.py`
- **Tests**: `tests/`

### Documentation
- **All docs**: `docs/`
- **Guides**: `docs/guides/`
- **Reports**: `docs/test-reports/`
- **Research**: `docs/api-research/`

### Generated Files
- **Logs**: `logs/`
- **Test results**: `reports/`

---

## ⚡ Common Commands

```bash
# Start server
python run.py

# Run basic tests
python tests/test_api.py

# Run advanced tests
python tests/test_search_advanced.py

# View documentation index
cat docs/INDEX.md

# View quick start
cat docs/guides/QUICKSTART.md

# Check server health
curl http://localhost:8000/health

# View logs
tail -f logs/api_server.log
```

---

## 📍 Important Files

| File | Purpose | Location |
|------|---------|----------|
| `run.py` | Start the server | Root |
| `requirements.txt` | Dependencies | Root |
| `docs/INDEX.md` | Documentation index | docs/ |
| `docs/README.md` | Main docs | docs/ |
| `app/main.py` | FastAPI app | app/ |
| `tests/test_api.py` | Test suite | tests/ |

---

**Need help?** Start with `docs/INDEX.md` or `docs/guides/QUICKSTART.md`

**Last Updated**: 2025-10-25
