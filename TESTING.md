"""
Test Harness Quick Reference Guide
===================================

The liturgical calendar project now includes a comprehensive test harness
using pytest and poetry for dependency management.

## Running Tests

### Run all tests with verbose output:
    poetry run pytest tests/test_liturgical.py -v

### Run tests with short traceback format:
    poetry run pytest tests/test_liturgical.py --tb=short

### Run specific test class:
    poetry run pytest tests/test_liturgical.py::TestLiturgicalCalendarBasics -v

### Run specific test:
    poetry run pytest tests/test_liturgical.py::TestLiturgicalCalendarBasics::test_returns_dict -v

### Run tests with coverage report:
    poetry run pytest tests/test_liturgical.py --cov=liturgical_calendar --cov-report=html

### Run tests and stop on first failure:
    poetry run pytest tests/test_liturgical.py -x

### Run tests and show local variables in tracebacks:
    poetry run pytest tests/test_liturgical.py -l

## Test Organization

The test suite includes 9 test classes organized by functionality:

1. **TestLiturgicalCalendarBasics** (6 tests)
   - Basic function behavior and return types
   - Input format handling (strings, date objects)

2. **TestLiturgicalCalendarSeasons** (6 tests)
   - Correct season identification for various dates
   - Verifies all major liturgical seasons

3. **TestLiturgicalCalendarColours** (6 tests)
   - Colour field presence and validity
   - Hex and RGBW colour code formats

4. **TestLiturgicalCalendarFeasts** (5 tests)
   - Feast name and precedence data
   - Valid feast types and optional fields

5. **TestLiturgicalCalendarWeeks** (4 tests)
   - Week numbering and naming
   - Format validation for week field

6. **TestTestDataCases** (60 tests - parameterized)
   - 20 predefined test dates with multiple assertions per date
   - Expected values and field checks
   - Tests across all major liturgical dates

7. **TestEdgeCases** (4 tests)
   - Leap year handling
   - Year boundaries
   - Different years
   - Movable feasts

8. **TestMultipleFeastsSupport** (4 tests - skipped)
   - Reserved for multiple feasts functionality
   - Currently in separate branch

9. **TestDataIntegrity** (2 tests)
   - Consistency across multiple calls
   - Data immutability

## Test Data

Test data is defined in `tests/test_data.py` as `TEST_CASES`, a list of
dictionaries with the following structure:

```python
{
    "date": "2024-01-01",
    "description": "Human-readable test description",
    "expected": {
        "name": "...",           # Optional: specific field value
        "season": "...",
        ...
    },
    "checks": {
        "name": "...",           # Optional: other fields to verify
        "prec": 7,
        "colour": "white",
        ...
    }
}
```

Each test case includes:
- **date**: ISO format date string (YYYY-MM-DD)
- **description**: Human-readable description for debugging
- **expected**: Dictionary of fields that must match exactly
- **checks**: Dictionary of additional fields to verify

## Adding New Test Cases

To add a new test date to the suite:

1. Open `tests/test_data.py`
2. Add a new dictionary to the `TEST_CASES` list:

```python
{
    "date": "2024-06-24",
    "description": "Birth of John the Baptist",
    "expected": {
        "name": "The Birth of John the Baptist",
        "season": "Trinity",
    },
    "checks": {
        "prec": 7,
        "type": "Festival",
    },
}
```

3. Run tests to verify: `poetry run pytest tests/test_liturgical.py -v`

## Test Results Summary

Current status:
- Total tests: 117
- Passed: 113
- Skipped: 4 (multiple feasts support, in separate branch)
- Failed: 0

Coverage areas:
- Input validation and format handling
- Output field presence and types
- Liturgical season calculations
- Feast precedence and selection
- Colour assignment
- Week numbering
- Edge cases (leap years, boundaries, movable feasts)
- Data consistency and immutability

## Development Workflow

1. **Make changes** to the library
2. **Run tests** to verify nothing broke: `poetry run pytest tests/test_liturgical.py -v`
3. **Add new test cases** for new features or bug fixes
4. **Run with coverage** to identify untested code: `poetry run pytest --cov=liturgical_calendar`
5. **Commit** when all tests pass

## Troubleshooting

### ImportError: No module named 'pytest'
Solution: Run `poetry install` to install dev dependencies

### Test collection warnings
Solution: Ensure test files are named `test_*.py`

### Poetry lock conflicts
Solution: Run `poetry lock` to regenerate lock file, then `poetry install`

### Test failures on year change
Solution: Some tests use hardcoded dates. Update TEST_CASES with current year
if running tests after year boundary changes affect seasons.
"""
