"""
Test data for liturgical calendar tests.

This module contains test cases with dates and expected results to validate
the liturgical_calendar function returns correct data.
"""

TEST_CASES = [
    {
        "date": "2024-01-01",
        "description": "New Year's Day - Circumcision",
        "expected": {
            "name": "The Naming and Circumcision of Jesus",
            "season": "Christmas",
            "week": "Christmas 1",
        },
        "checks": {
            "name": "The Naming and Circumcision of Jesus",
            "season": "Christmas",
            "prec": 7,
            "colour": "white",
            "colourcode": "#fffff6",
        },
    },
    {
        "date": "2024-01-06",
        "description": "Epiphany",
        "expected": {
            "name": "Epiphany",
            "season": "Epiphany",
        },
        "checks": {
            "name": "Epiphany",
            "season": "Epiphany",
            "prec": 9,
        },
    },
    {
        "date": "2024-02-02",
        "description": "Presentation of Christ at the Temple",
        "expected": {
            "name": "Presentation of Christ at the Temple",
            "season": "Epiphany",
        },
        "checks": {
            "name": "Presentation of Christ at the Temple",
            "season": "Epiphany",
            "prec": 9,
            "type": "Principal Feast",
        },
    },
    {
        "date": "2024-02-14",
        "description": "Valentine's Day - Ash Wednesday (Ash Wednesday takes precedence)",
        "expected": {
            "season": "Lent",
        },
        "checks": {
            "name": "Ash Wednesday",
            "prec": 9,
        },
    },
    {
        "date": "2024-02-15",
        "description": "February 15 - Multiple feasts: Thomas Bray and Twenty-One Martyrs of Libya",
        "expected": {
            "season": "Lent",
        },
        "checks": {
            "season": "Lent",
            "prec": 3,
        },
    },
    {
        "date": "2024-03-17",
        "description": "Saint Patrick's Day - in Lent (Lent Sunday takes precedence)",
        "expected": {
            "season": "Lent",
        },
        "checks": {
            "season": "Lent",
        },
    },
    {
        "date": "2024-03-29",
        "description": "Good Friday (movable)",
        "expected": {
            "season": "Holy Week",
        },
        "checks": {
            "name": "Good Friday",
            "prec": 9,
            "colour": "not given",
        },
    },
    {
        "date": "2024-03-31",
        "description": "Easter Sunday 2024",
        "expected": {
            "name": "Easter",
            "season": "Easter",
        },
        "checks": {
            "name": "Easter",
            "season": "Easter",
            "prec": 9,
            "type": "Principal Feast",
            "colour": "white",
        },
    },
    {
        "date": "2024-04-21",
        "description": "Easter 3 Sunday",
        "expected": {
            "season": "Easter",
        },
        "checks": {
            "season": "Easter",
            "prec": 5,
            "type": "Sunday",
        },
    },
    {
        "date": "2024-05-19",
        "description": "Pentecost - Whit Sunday",
        "expected": {
            "name": "Pentecost",
            "season": "Pentecost",
        },
        "checks": {
            "name": "Pentecost",
            "season": "Pentecost",
            "prec": 9,
            "colour": "red",
        },
    },
    {
        "date": "2024-05-26",
        "description": "Trinity Sunday",
        "expected": {
            "name": "Trinity",
        },
        "checks": {
            "name": "Trinity",
            "prec": 9,
            "type": "Principal Feast",
        },
    },
    {
        "date": "2024-06-29",
        "description": "Peter and Paul, Apostles",
        "expected": {
            "season": "Trinity",
        },
        "checks": {
            "name": "Peter and Paul, Apostles",
            "prec": 7,
            "martyr": 1,
        },
    },
    {
        "date": "2024-08-15",
        "description": "The Blessed Virgin Mary",
        "expected": {
            "season": "Trinity",
        },
        "checks": {
            "name": "The Blessed Virgin Mary",
            "prec": 7,
        },
    },
    {
        "date": "2024-09-01",
        "description": "Festival of Creation in Christ - first Sunday of September",
        "expected": {
            "season": "Trinity",
        },
        "checks": {
            "name": "Festival of Creation in Christ",
            "prec": 7,
            "type": "Festival",
        },
    },
    {
        "date": "2024-09-29",
        "description": "Michael and All Angels (Michaelmas)",
        "expected": {
            "season": "Trinity",
        },
        "checks": {
            "name": "Michael and All Angels",
            "prec": 7,
        },
    },
    {
        "date": "2024-10-31",
        "description": "All Saints Day observance",
        "expected": {
            "season": "Trinity",
        },
        "checks": {
            "season": "Trinity",
        },
    },
    {
        "date": "2024-11-01",
        "description": "All Saints Day",
        "expected": {
            "season": "Trinity",
        },
        "checks": {
            "name": "All Saints",
            "prec": 9,
        },
    },
    {
        "date": "2024-11-03",
        "description": "Sunday before Advent",
        "expected": {
            "season": "before Advent",
        },
        "checks": {
            "season": "before Advent",
        },
    },
    {
        "date": "2024-12-01",
        "description": "Advent Sunday 2024",
        "expected": {
            "season": "Advent",
            "week": "Advent 1",
        },
        "checks": {
            "name": "Advent Sunday",
            "season": "Advent",
            "colour": "purple",
            "prec": 8,
        },
    },
    {
        "date": "2024-12-25",
        "description": "Christmas Day",
        "expected": {
            "name": "Christmas",
            "season": "Christmas",
        },
        "checks": {
            "name": "Christmas",
            "season": "Christmas",
            "prec": 9,
            "colour": "white",
        },
    },
    {
        "date": "2024-12-28",
        "description": "The Holy Innocents",
        "expected": {
            "season": "Christmas",
        },
        "checks": {
            "name": "The Holy Innocents",
            "prec": 7,
            "martyr": 1,
        },
    },
    {
        "date": "2025-01-01",
        "description": "New Year 2025",
        "expected": {
            "season": "Christmas",
        },
        "checks": {
            "name": "The Naming and Circumcision of Jesus",
            "season": "Christmas",
        },
    },
    {
        "date": "2027-01-01",
        "description": "New Year 2027 - Circumcision",
        "expected": {
            "name": "The Naming and Circumcision of Jesus",
            "season": "Christmas",
        },
        "checks": {
            "name": "The Naming and Circumcision of Jesus",
            "season": "Christmas",
            "prec": 7,
            "colour": "white",
        },
    },
    {
        "date": "2027-01-06",
        "description": "Epiphany 2027",
        "expected": {
            "name": "Epiphany",
            "season": "Epiphany",
        },
        "checks": {
            "name": "Epiphany",
            "season": "Epiphany",
            "prec": 9,
        },
    },
    {
        "date": "2027-02-02",
        "description": "Presentation of Christ at the Temple 2027",
        "expected": {
            "name": "Presentation of Christ at the Temple",
            "season": "Epiphany",
        },
        "checks": {
            "name": "Presentation of Christ at the Temple",
            "season": "Epiphany",
            "prec": 9,
            "type": "Principal Feast",
        },
    },
    {
        "date": "2027-03-10",
        "description": "Ash Wednesday falls after Epiphany in 2027",
        "expected": {
            "season": "Lent",
        },
        "checks": {
            "season": "Lent",
        },
    },
    {
        "date": "2027-04-18",
        "description": "Easter 4 Sunday 2027 (Easter on 2027-04-11)",
        "expected": {
            "season": "Easter",
        },
        "checks": {
            "season": "Easter",
            "prec": 5,
            "type": "Sunday",
        },
    },
    {
        "date": "2027-05-09",
        "description": "Easter 7 Sunday 2027",
        "expected": {
            "season": "Easter",
        },
        "checks": {
            "season": "Easter",
            "prec": 5,
            "type": "Sunday",
        },
    },
    {
        "date": "2027-05-30",
        "description": "Trinity 1 Sunday 2027 (Pentecost on 2027-05-30)",
        "expected": {
            "season": "Trinity",
        },
        "checks": {
            "season": "Trinity",
            "prec": 5,
            "type": "Sunday",
        },
    },
    {
        "date": "2027-06-06",
        "description": "Trinity 2 Sunday 2027",
        "expected": {
            "season": "Trinity",
        },
        "checks": {
            "season": "Trinity",
            "prec": 5,
            "type": "Sunday",
        },
    },
    {
        "date": "2027-06-29",
        "description": "Peter and Paul, Apostles 2027",
        "expected": {
            "season": "Trinity",
        },
        "checks": {
            "name": "Peter and Paul, Apostles",
            "prec": 7,
            "martyr": 1,
        },
    },
    {
        "date": "2027-08-15",
        "description": "The Blessed Virgin Mary 2027",
        "expected": {
            "season": "Trinity",
        },
        "checks": {
            "name": "The Blessed Virgin Mary",
            "prec": 7,
        },
    },
    {
        "date": "2027-09-29",
        "description": "Michael and All Angels (Michaelmas) 2027",
        "expected": {
            "season": "Trinity",
        },
        "checks": {
            "name": "Michael and All Angels",
            "prec": 7,
        },
    },
    {
        "date": "2027-11-01",
        "description": "All Saints Day 2027 (falls in before Advent)",
        "expected": {
            "season": "before Advent",
        },
        "checks": {
            "name": "All Saints",
            "prec": 9,
        },
    },
    {
        "date": "2027-12-01",
        "description": "Early December 2027",
        "expected": {
            "season": "Advent",
        },
        "checks": {
            "season": "Advent",
        },
    },
    {
        "date": "2027-12-25",
        "description": "Christmas Day 2027",
        "expected": {
            "name": "Christmas",
            "season": "Christmas",
        },
        "checks": {
            "name": "Christmas",
            "season": "Christmas",
            "prec": 9,
            "colour": "white",
        },
    },
]
