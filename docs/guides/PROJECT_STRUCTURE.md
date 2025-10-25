# Yellow Pages Thailand API Wrapper - Project Structure

## 📁 Directory Organization

```
yp_th/
├── app/                          # Application source code
│   ├── __init__.py              # Package initialization
│   ├── main.py                  # FastAPI application and routes
│   ├── models.py                # Pydantic data models
│   └── config.py                # Configuration management
│
├── tests/                        # Test suites
│   ├── __init__.py              # Test package initialization
│   ├── test_api.py              # Basic API test suite (17 tests)
│   └── test_search_advanced.py  # Advanced search tests (11 tests)
│
├── docs/                         # Documentation
│   ├── README.md                # Project documentation
│   ├── yellowpages-api-findings.md  # API research & findings
│   ├── API_TEST_REPORT.md       # Comprehensive test report
│   ├── TESTING_SUMMARY.md       # Complete testing summary
│   ├── test_report_*.md         # Generated test reports
│   └── advanced_search_test_report_*.md
│
├── reports/                      # Test result reports
│   └── test_results_*.json      # Machine-readable test results
│
├── logs/                         # Application logs
│   ├── api_server.log           # Server runtime logs
│   └── server.log               # Additional server logs
│
├── venv/                         # Python virtual environment
│
├── .env.example                  # Environment variables template
├── .gitignore                    # Git ignore rules
├── requirements.txt              # Python dependencies
├── run.py                        # Application entry point
└── PROJECT_STRUCTURE.md          # This file

```

## 📦 Core Components

### `/app` - Application Code

**main.py** (10,297 bytes)
- FastAPI application instance
- API endpoints and routes
- Middleware configuration
- Error handlers
- Request/response logic

**models.py** (3,038 bytes)
- Pydantic models for data validation
- Request/response schemas
- Type definitions

**config.py** (1,086 bytes)
- Application settings
- Environment variable management
- Configuration constants

### `/tests` - Test Suites

**test_api.py** (27,940 bytes)
- 17 comprehensive tests
- General endpoint testing
- Search functionality tests
- Error handling validation
- Performance testing
- Automatic report generation

**test_search_advanced.py** (22,003 bytes)
- 11 advanced search tests
- Business search validation
- Catalog search testing
- Map search verification
- Upstream HTML validation
- Multi-language support testing

### `/docs` - Documentation

**README.md** (8,872 bytes)
- Project overview
- Installation instructions
- API usage guide
- Configuration details
- Deployment instructions

**yellowpages-api-findings.md** (8,383 bytes)
- Original API research
- Endpoint discoveries
- Technical architecture
- API limitations
- Discovery methods

**API_TEST_REPORT.md** (15,467 bytes)
- Comprehensive test report
- Executive summary
- Detailed test results
- Performance metrics
- Recommendations

**TESTING_SUMMARY.md** (11,396 bytes)
- Complete testing overview
- All test results consolidated
- Production readiness assessment
- Enhancement recommendations

### `/reports` - Test Results

Contains machine-readable JSON test results:
- test_results_YYYYMMDD_HHMMSS.json

These files can be used for:
- CI/CD integration
- Automated reporting
- Trend analysis

### `/logs` - Application Logs

**api_server.log**
- Server startup/shutdown logs
- Request logs
- Error logs
- Performance metrics

**server.log**
- Additional server runtime information
- Debug information

## 🚀 Running the Application

### Method 1: Using run.py (Recommended)

```bash
# Activate virtual environment
source venv/bin/activate

# Run the application
python run.py
```

### Method 2: Using uvicorn directly

```bash
# From project root
source venv/bin/activate
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Method 3: Production deployment

```bash
# Using gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## 🧪 Running Tests

### Run all basic tests

```bash
source venv/bin/activate
python -m pytest tests/test_api.py -v

# Or run directly
python tests/test_api.py
```

### Run advanced search tests

```bash
source venv/bin/activate
python tests/test_search_advanced.py
```

### Run all tests

```bash
source venv/bin/activate
python tests/test_api.py && python tests/test_search_advanced.py
```

## 📝 Configuration

### Environment Variables

Create a `.env` file based on `.env.example`:

```bash
cp .env.example .env
```

Edit `.env` with your settings:

```env
DEBUG=True
LOG_LEVEL=INFO
PORT=8000
HOST=0.0.0.0
REQUEST_TIMEOUT=30
```

### Configuration Files

- **requirements.txt**: Python package dependencies
- **.gitignore**: Files to exclude from version control
- **.env.example**: Template for environment variables

## 📊 File Sizes & Statistics

### Application Code
- Total Lines of Code (app/): ~450 lines
- Test Code (tests/): ~1,230 lines
- Documentation (docs/): ~800 lines

### Code Distribution
- Python: 100%
- Configuration: YAML, ENV
- Documentation: Markdown

## 🔄 Maintenance

### Adding New Endpoints

1. Define models in `app/models.py`
2. Add route in `app/main.py`
3. Write tests in `tests/`
4. Update documentation in `docs/`

### Updating Dependencies

```bash
# Update requirements.txt
pip freeze > requirements.txt

# Or update specific package
pip install --upgrade package-name
pip freeze > requirements.txt
```

### Generating Test Reports

Test reports are automatically generated when running test scripts:
- Basic tests: `test_report_YYYYMMDD_HHMMSS.md`
- Advanced tests: `advanced_search_test_report_YYYYMMDD_HHMMSS.md`
- JSON results: `test_results_YYYYMMDD_HHMMSS.json`

## 📦 Dependencies

Key dependencies (see requirements.txt for full list):
- FastAPI 0.115.5
- Uvicorn 0.32.1
- Pydantic 2.10.3
- HTTPX 0.28.1
- Python-dotenv 1.0.1
- Gunicorn 23.0.0

## 🔐 Security

- No secrets committed to repository
- Environment variables for sensitive data
- CORS properly configured
- Input validation via Pydantic
- Error messages don't leak sensitive info

## 📈 Metrics

### Test Coverage
- **28 total tests**
- **100% pass rate**
- **All endpoints covered**

### Performance
- Average response time: ~130ms
- Internal endpoints: <20ms
- Upstream API calls: 180-880ms

## 🎯 Best Practices

1. **Always use virtual environment**
2. **Run tests before committing**
3. **Update documentation when adding features**
4. **Keep logs directory clean (gitignored)**
5. **Use environment variables for configuration**
6. **Follow existing code patterns**

## 📚 Additional Resources

- API Documentation: http://localhost:8000/docs (when running)
- ReDoc: http://localhost:8000/redoc
- Health Check: http://localhost:8000/health

## 🤝 Contributing

1. Create feature branch
2. Write code following existing patterns
3. Add tests for new functionality
4. Update documentation
5. Run all tests
6. Submit pull request

## 📄 License

[Specify your license here]

---

**Last Updated**: 2025-10-25
**Version**: 1.0.0
**Status**: Production Ready
