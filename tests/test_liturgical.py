"""
Test suite for the liturgical calendar library.

Tests verify that the liturgical_calendar function returns correct data
for various dates throughout the liturgical year.
"""

import pytest
from datetime import date as date_type
from liturgical_calendar.liturgical import liturgical_calendar
from tests.test_data import TEST_CASES


class TestLiturgicalCalendarBasics:
    """Basic tests for liturgical_calendar function."""

    def test_returns_dict(self):
        """Test that liturgical_calendar returns a dictionary."""
        result = liturgical_calendar("2024-01-01")
        assert isinstance(result, dict), "Result should be a dictionary"

    def test_has_required_fields(self):
        """Test that result contains all required fields."""
        result = liturgical_calendar("2024-01-01")
        required_fields = ["name", "season", "week", "date", "prec", "colour", "colourcode"]
        for field in required_fields:
            assert field in result, f"Result missing required field: {field}"

    def test_date_field_is_date_object(self):
        """Test that the date field is a proper date object."""
        result = liturgical_calendar("2024-01-01")
        assert isinstance(result["date"], date_type), "date field should be a date object"

    def test_accepts_string_date(self):
        """Test that function accepts string dates in YYYY-MM-DD format."""
        result = liturgical_calendar("2024-01-01")
        assert result["date"] == date_type(2024, 1, 1)

    def test_accepts_date_object(self):
        """Test that function accepts date objects."""
        test_date = date_type(2024, 1, 1)
        result = liturgical_calendar(test_date)
        assert result["date"] == test_date

    def test_handles_today_implicit(self):
        """Test that function can be called without arguments (uses today's date)."""
        result = liturgical_calendar(None)
        assert isinstance(result, dict)
        assert "date" in result


class TestLiturgicalCalendarSeasons:
    """Tests for liturgical seasons."""

    def test_christmas_season_dates(self):
        """Test that Christmas season dates are correctly identified."""
        result = liturgical_calendar("2024-01-01")
        assert result["season"] == "Christmas"

    def test_epiphany_season_dates(self):
        """Test that Epiphany season dates are correctly identified."""
        result = liturgical_calendar("2024-01-15")
        assert result["season"] == "Epiphany"

    def test_lent_season_dates(self):
        """Test that Lent season dates are correctly identified."""
        result = liturgical_calendar("2024-03-10")
        assert result["season"] == "Lent"

    def test_easter_season_dates(self):
        """Test that Easter season dates are correctly identified."""
        result = liturgical_calendar("2024-04-07")
        assert result["season"] == "Easter"

    def test_advent_season_dates(self):
        """Test that Advent season dates are correctly identified."""
        result = liturgical_calendar("2024-12-10")
        assert result["season"] == "Advent"

    def test_trinity_season_dates(self):
        """Test that Trinity/Ordinary Time season dates are correctly identified."""
        result = liturgical_calendar("2024-07-01")
        assert result["season"] in ["Trinity", "Ordinary Time"]


class TestLiturgicalCalendarColours:
    """Tests for liturgical colours."""

    def test_colour_field_exists(self):
        """Test that colour field is present in results."""
        result = liturgical_calendar("2024-01-01")
        assert "colour" in result
        assert result["colour"] is not None

    def test_valid_colour_names(self):
        """Test that colour values are valid."""
        valid_colours = ["white", "red", "rose", "purple", "green", "not given"]
        result = liturgical_calendar("2024-01-01")
        assert result["colour"] in valid_colours

    def test_colourcode_field_exists(self):
        """Test that colourcode field is present."""
        result = liturgical_calendar("2024-01-01")
        assert "colourcode" in result

    def test_colourcode_is_hex(self):
        """Test that colourcode is a valid hex code."""
        result = liturgical_calendar("2024-01-01")
        colourcode = result["colourcode"]
        assert colourcode.startswith("#"), "Colourcode should start with #"
        assert len(colourcode) == 7, "Colourcode should be 7 characters (#RRGGBB)"

    def test_colourcode_rgbw_exists(self):
        """Test that RGBW colourcode exists."""
        result = liturgical_calendar("2024-01-01")
        assert "colourcode_rgbw" in result

    def test_colourcode_rgbw_is_tuple(self):
        """Test that RGBW colourcode is a tuple."""
        result = liturgical_calendar("2024-01-01")
        assert isinstance(result["colourcode_rgbw"], tuple)
        assert len(result["colourcode_rgbw"]) == 4


class TestLiturgicalCalendarFeasts:
    """Tests for feast data."""

    def test_feast_names_exist(self):
        """Test that feast names are present."""
        result = liturgical_calendar("2024-01-01")
        assert "name" in result
        assert isinstance(result["name"], str)
        assert len(result["name"]) > 0

    def test_feast_precedence_exists(self):
        """Test that precedence field exists and is numeric."""
        result = liturgical_calendar("2024-01-01")
        assert "prec" in result
        assert isinstance(result["prec"], int)

    def test_feast_type_exists(self):
        """Test that feast type field exists."""
        result = liturgical_calendar("2024-01-01")
        assert "type" in result or result["prec"] == 5

    def test_valid_feast_precedences(self):
        """Test that precedence values are valid."""
        valid_prec = [3, 4, 5, 7, 8, 9]
        result = liturgical_calendar("2024-01-01")
        assert result["prec"] in valid_prec

    def test_feast_url_field(self):
        """Test that feast has URL field when applicable."""
        result = liturgical_calendar("2024-01-01")
        # URL may not always be present, but if it is, should be a string
        if "url" in result:
            assert isinstance(result["url"], str)
            assert result["url"].startswith("http")


class TestLiturgicalCalendarWeeks:
    """Tests for week numbering."""

    def test_week_field_exists(self):
        """Test that week field is present."""
        result = liturgical_calendar("2024-01-01")
        assert "week" in result

    def test_week_is_string(self):
        """Test that week field is a string."""
        result = liturgical_calendar("2024-01-01")
        assert isinstance(result["week"], str)

    def test_advent_week_numbering(self):
        """Test that Advent weeks are numbered correctly."""
        # First Sunday of Advent
        result = liturgical_calendar("2024-12-01")
        assert "Advent" in result["week"]
        assert "1" in result["week"]

    def test_easter_week_numbering(self):
        """Test that Easter weeks are numbered correctly."""
        result = liturgical_calendar("2024-04-07")
        assert "Easter" in result["week"]


class TestTestDataCases:
    """Tests using predefined test data."""

    @pytest.mark.parametrize("test_case", TEST_CASES)
    def test_date_returns_dict(self, test_case):
        """Test that all test dates return a dictionary."""
        result = liturgical_calendar(test_case["date"])
        assert isinstance(result, dict), f"Failed for {test_case['description']}: {test_case['date']}"

    @pytest.mark.parametrize("test_case", TEST_CASES)
    def test_date_has_required_fields(self, test_case):
        """Test that all test dates have required fields."""
        result = liturgical_calendar(test_case["date"])
        required_fields = ["name", "season", "date", "prec"]
        for field in required_fields:
            assert field in result, (
                f"Failed for {test_case['description']}: "
                f"Missing field '{field}' in result"
            )

    @pytest.mark.parametrize("test_case", TEST_CASES)
    def test_expected_values(self, test_case):
        """Test that expected values match for test cases."""
        result = liturgical_calendar(test_case["date"])
        expected = test_case.get("expected", {})

        for field, value in expected.items():
            assert field in result, (
                f"Failed for {test_case['description']}: "
                f"Field '{field}' not in result"
            )
            assert result[field] == value, (
                f"Failed for {test_case['description']}: "
                f"Expected {field}='{value}', got '{result[field]}'"
            )

    @pytest.mark.parametrize("test_case", TEST_CASES)
    def test_field_checks(self, test_case):
        """Test specific field values in results."""
        result = liturgical_calendar(test_case["date"])
        checks = test_case.get("checks", {})

        for field, expected_value in checks.items():
            assert field in result, (
                f"Failed for {test_case['description']}: "
                f"Field '{field}' not in result"
            )
            assert result[field] == expected_value, (
                f"Failed for {test_case['description']}: "
                f"Expected {field}='{expected_value}', got '{result[field]}'"
            )


class TestEdgeCases:
    """Tests for edge cases and error handling."""

    def test_leap_year_february_29(self):
        """Test that leap year February 29 is handled correctly."""
        result = liturgical_calendar("2024-02-29")
        assert isinstance(result, dict)
        assert result["date"] == date_type(2024, 2, 29)

    def test_year_boundaries(self):
        """Test that year boundaries are handled correctly."""
        # Last day of year
        result_dec31 = liturgical_calendar("2024-12-31")
        assert result_dec31["date"] == date_type(2024, 12, 31)

        # First day of year
        result_jan1 = liturgical_calendar("2025-01-01")
        assert result_jan1["date"] == date_type(2025, 1, 1)

    def test_different_years(self):
        """Test that different years are handled correctly."""
        # Same date in different years should have different Easter
        result_2024 = liturgical_calendar("2024-04-21")
        result_2025 = liturgical_calendar("2025-04-20")

        # Both should return valid results
        assert isinstance(result_2024, dict)
        assert isinstance(result_2025, dict)

    def test_movable_feasts(self):
        """Test that movable feasts (Easter-dependent) work correctly."""
        # Good Friday 2024 (March 29)
        result_2024 = liturgical_calendar("2024-03-29")
        assert "Good Friday" in result_2024["name"]

        # Good Friday 2025 (April 18)
        result_2025 = liturgical_calendar("2025-04-18")
        assert "Good Friday" in result_2025["name"]


class TestMultipleFeastsSupport:
    """Tests for the multiple feasts functionality."""

    def test_lookup_feast_returns_list(self):
        """Test that lookup_feast returns a list."""
        from liturgical_calendar.feasts import lookup_feast

        result = lookup_feast(10101)
        assert isinstance(result, list)

    def test_lookup_feast_empty_result(self):
        """Test that lookup_feast returns empty list for non-existent dates."""
        from liturgical_calendar.feasts import lookup_feast

        result = lookup_feast(99999)
        assert result == []

    def test_lookup_feast_single_feast(self):
        """Test that lookup_feast returns list with single feast."""
        from liturgical_calendar.feasts import lookup_feast

        result = lookup_feast(10101)
        assert len(result) >= 1
        assert isinstance(result[0], dict)
        assert "name" in result[0]

    def test_lookup_feast_multiple_feasts(self):
        """Test that lookup_feast returns multiple feasts for dates like Feb 15."""
        from liturgical_calendar.feasts import lookup_feast

        # Feb 15 has multiple feasts: Thomas Bray and Twenty-One Martyrs of Libya
        result = lookup_feast(10215)
        assert len(result) >= 2
        assert isinstance(result, list)
        assert all(isinstance(feast, dict) for feast in result)
        feast_names = [f.get("name") for f in result]
        assert "Thomas Bray" in feast_names
        assert "The Twenty-One Martyrs of Libya" in feast_names

    def test_lookup_feast_feast_has_type_info(self):
        """Test that feasts have type information added."""
        from liturgical_calendar.feasts import lookup_feast

        result = lookup_feast(10101)
        assert len(result) > 0
        feast = result[0]
        # Should have type info added by lookup_feast
        if feast["prec"] in [3, 4, 7, 9]:
            assert "type" in feast or feast["prec"] == 5


class TestDataIntegrity:
    """Tests to verify data integrity across multiple calls."""

    def test_consistent_results(self):
        """Test that multiple calls return consistent results."""
        result1 = liturgical_calendar("2024-01-01")
        result2 = liturgical_calendar("2024-01-01")

        assert result1["name"] == result2["name"]
        assert result1["season"] == result2["season"]
        assert result1["prec"] == result2["prec"]

    def test_no_mutation_of_data(self):
        """Test that modifying result doesn't affect subsequent calls."""
        result1 = liturgical_calendar("2024-01-01")
        original_name = result1["name"]

        # Modify the result
        result1["name"] = "MODIFIED"

        # Get a fresh result
        result2 = liturgical_calendar("2024-01-01")
        assert result2["name"] == original_name


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
