# Yellow Pages Thailand API Wrapper - Quick Start Guide

## 🚀 5-Minute Setup

### 1. Install Dependencies

```bash
cd /home/ubuntu/code/yp_th
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 2. Start the Server

```bash
# Method 1: Using run script (recommended)
python run.py

# Method 2: Using uvicorn directly
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 3. Test the API

```bash
# Health check
curl http://localhost:8000/health

# Auto-suggest
curl "http://localhost:8000/api/auto-suggest?q=restaurant"

# Business search
curl "http://localhost:8000/search/business?q=hotel&w=bangkok"
```

### 4. View Documentation

Open in browser:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📋 Common Commands

### Run Tests

```bash
# Basic API tests (17 tests)
python tests/test_api.py

# Advanced search tests (11 tests)
python tests/test_search_advanced.py
```

### View Logs

```bash
# Real-time logs
tail -f logs/api_server.log

# All logs
cat logs/api_server.log
```

### Stop Server

```bash
# Find process
lsof -i :8000

# Kill process
pkill -f "uvicorn app.main"
```

## 🔧 Configuration

Create `.env` file:

```bash
cp .env.example .env
```

Edit `.env`:

```env
DEBUG=True
PORT=8000
LOG_LEVEL=INFO
```

## 📊 Project Structure

```
yp_th/
├── app/           # Application code
├── tests/         # Test suites
├── docs/          # Documentation
├── reports/       # Test results
├── logs/          # Server logs
└── venv/          # Virtual environment
```

## 🎯 API Endpoints

| Endpoint | Description | Example |
|----------|-------------|---------|
| `/` | API info | `curl http://localhost:8000/` |
| `/health` | Health check | `curl http://localhost:8000/health` |
| `/api/auto-suggest` | Search suggestions | `curl http://localhost:8000/api/auto-suggest?q=dog` |
| `/api/notifications` | User notifications | `curl http://localhost:8000/api/notifications` |
| `/api/advertisements` | Get ads | `curl "http://localhost:8000/api/advertisements?category=test&zone=1"` |
| `/search/business` | Business search | `curl "http://localhost:8000/search/business?q=hotel&w=bangkok"` |
| `/search/catalog` | Catalog search | `curl "http://localhost:8000/search/catalog?qc=laptop"` |
| `/search/map` | Map search | `curl "http://localhost:8000/search/map?qm=cafe&w=phuket"` |

## 💡 Pro Tips

1. **Use virtual environment** - Always activate venv
2. **Check logs** - Tail logs for debugging
3. **Run tests** - Before deploying changes
4. **Use Swagger UI** - For interactive testing
5. **Read docs** - Check docs/ folder for details

## 🐛 Troubleshooting

### Port already in use

```bash
# Find and kill process
lsof -i :8000
kill -9 <PID>
```

### Import errors

```bash
# Ensure you're in venv
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Tests failing

```bash
# Make sure server is running
python run.py &

# Wait for server to start
sleep 3

# Run tests
python tests/test_api.py
```

## 📚 Next Steps

1. Read full documentation: `docs/README.md`
2. Review API findings: `docs/yellowpages-api-findings.md`
3. Check test reports: `docs/API_TEST_REPORT.md`
4. View project structure: `PROJECT_STRUCTURE.md`

## ✅ Verification

Verify everything works:

```bash
# 1. Server responds
curl http://localhost:8000/health

# Expected: {"status":"healthy","version":"1.0.0","upstream":"https://www.yellowpages.co.th"}

# 2. API docs accessible
curl -I http://localhost:8000/docs

# Expected: HTTP/1.1 200 OK

# 3. Search works
curl "http://localhost:8000/api/auto-suggest?q=dog"

# Expected: {"catalog":[...]}
```

## 🎉 You're Ready!

The API wrapper is now running and ready to use. Visit http://localhost:8000/docs for interactive API documentation.

---

**Need Help?** Check the full documentation in `docs/README.md`
