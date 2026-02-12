# GitHub API Testing with Pytest

A comprehensive demonstration project showcasing testing strategies with the GitHub Public API using Pytest and Flask. This project serves as a practical example for learning automated testing patterns.

## 🚀 Features

- **Flask Web Application**: Simple API endpoint that fetches GitHub users
- **Service Layer**: Clean separation of concerns with dedicated service for API calls
- **Comprehensive Testing Suite**:
  - Unit tests with mocking
  - Integration tests with real API calls
  - Parameterized tests for edge cases
  - Error handling tests
  - Functional tests for Flask routes
  - Performance benchmarks
  - Regression tests
- **Professional Test Structure**: Organized by test type with proper fixtures and markers

## 📁 Project Structure

```
github_api_tests/
├── app.py                     # Flask web application (main entry point)
├── services/
│   └── github_service.py      # GitHub API service layer
├── tests/
│   ├── conftest.py            # Shared fixtures and test configuration
│   ├── test_users_unit.py     # Unit tests with mocks
│   ├── test_users_integration.py  # Integration tests (real API)
│   ├── test_parametrize.py    # Parameterized tests
│   ├── test_skip.py           # Skip marker examples
│   ├── test_fail.py           # xfail marker examples
│   ├── test_errors.py         # Error handling tests
│   ├── test_functional.py     # Functional tests (Flask routes)
│   ├── test_performace.py     # Performance benchmarks
│   └── test_regression.py     # Regression tests
├── pytest.ini                 # Pytest configuration
├── requirements.txt           # Project dependencies
└── README.md                 # This file
```

## 🛠️ Technologies Used

- **Python 3.14+** - Core programming language
- **Flask** - Web framework for the API
- **Requests** - HTTP client for GitHub API integration
- **Pytest** - Testing framework
- **Pytest-mock** - Mocking utilities
- **Pytest-cov** - Coverage reporting
- **Pytest-benchmark** - Performance testing

## 🚦 Quick Start

### Prerequisites

- Python 3.14 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/alisonamerico/github_api_tests.git
   cd github_api_tests
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 🧪 Running Tests

### Run All Tests
```bash
pytest
```

### Run Specific Test Types
```bash
# Run only unit tests
pytest -m unit

# Run only integration tests
pytest -m integration

# Run only regression tests
pytest -m regression

# Skip slow tests
pytest -m "not slow"

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_users_unit.py
```

### Run Performance Benchmarks
```bash
pytest --benchmark-only
```

### View Test Coverage
```bash
pytest --cov=app --cov-report=term-missing
```

## 🏃‍♂️ Running the Application

### Development Mode
```bash
python app.py
```
The application will start on `http://localhost:5000`

### API Endpoints

- `GET /users` - Fetches users from GitHub API
  - **Success**: Returns JSON array of users
  - **Error**: Returns JSON object with error message

## 📊 Test Results

Current test suite provides:
- **83% Code Coverage**
- **9 Passing Tests**
- **2 Skipped Tests** (development features, rate limiting)
- **2 Expected Failures** (known bugs)
- **Performance Benchmarks** with detailed metrics

## 🧪 Testing Concepts Demonstrated

### 1. AAA Pattern
- **Arrange**: Set up test data and mocks
- **Act**: Execute the function under test
- **Assert**: Verify the expected outcome

### 2. Mocking Strategy
- **Unit Tests**: Mock external dependencies to isolate business logic
- **Integration Tests**: Use real API calls for end-to-end validation
- **Error Tests**: Simulate failures using `side_effect`

### 3. Fixtures
- **Test Client**: Reusable Flask test client
- **Sample Data**: Consistent test data across tests
- **Dependency Injection**: Automatic fixture injection by Pytest

### 4. Test Markers
- **@pytest.mark.unit**: Fast, isolated tests
- **@pytest.mark.integration**: Tests requiring external services
- **@pytest.mark.regression**: Tests preventing bug recurrence
- **@pytest.mark.skip**: Skip tests under development
- **@pytest.mark.xfail**: Expected failures

### 5. Parameterized Testing
- **Multiple Scenarios**: Test different input values
- **Edge Cases**: Boundary conditions and special cases
- **Code Reuse**: Single test, multiple data sets

### 6. Error Handling
- **Network Timeouts**: Graceful handling of connection issues
- **HTTP Errors**: Proper error propagation
- **Rate Limiting**: Handling API restrictions

### 7. Performance Testing
- **Benchmarking**: Measure execution time
- **Regression Detection**: Performance changes over time
- **Metrics**: Detailed statistical analysis

## 🔧 Configuration

### Pytest Configuration (pytest.ini)
```ini
[pytest]
addopts = -ra -q --cov=app --cov-report=term-missing
markers =
    unit: marks tests as unit tests
    integration: marks tests as integration tests
    slow: marks tests as slow tests
    regression: marks tests as regression tests
```

### Environment Variables
No additional environment variables required.

## 🐛 Troubleshooting

### Common Issues

1. **GitHub API Rate Limiting**
   - **Problem**: 403 errors from GitHub API
   - **Solution**: Tests use mocks to avoid rate limiting

2. **Test Failures Due to Network**
   - **Problem**: Integration tests failing without internet
   - **Solution**: Skip integration tests with `pytest -m "not integration"`

3. **Virtual Environment Issues**
   - **Problem**: Import errors or wrong Python version
   - **Solution**: Ensure virtual environment is activated

### Debug Mode
Run tests with detailed output:
```bash
pytest -v -s --tb=long
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## 📝 License

This project is open source and available under the MIT License.

## 🔗 Related Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [GitHub API Documentation](https://docs.github.com/en/rest)
- [Complete Guide](https://alra.dev/posts/testing-github-apis-with-pytest-practice/) - Detailed tutorial explaining this project

## 📞 Support

For questions or issues:
- Open an issue on GitHub
- Check the detailed guide in `Complete Guide`
- Review test examples in the `tests/` directory

---

**Built with ❤️ for learning professional testing practices**
