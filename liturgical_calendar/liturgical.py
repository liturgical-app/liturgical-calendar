"""
This Python module will return the name, season, week number and liturgical
colour for any day in the Gregorian calendar, according to the Anglican
tradition of the Church of England.
"""

import sys
from datetime import datetime, date
from .funcs import get_easter, get_advent_sunday, date_to_days, day_of_week, add_delta_days, colour_code, colour_code_rgbw, sunday_name, get_sunday_occurrence
from .feasts import lookup_feast, lookup_nth_sunday_feast

##########################################################################

def liturgical_calendar(s_date: str, transferred: bool = False):
    """
    Return the liturgical colour for a given day
    This func contains the main logic
    """

    # s_date could in a variety of formats
    # We standardise to f_date as a Date
    if isinstance(s_date, datetime):
        # If datetime, strip it to the date
        f_date = s_date.date()
    elif isinstance(s_date, date):
        # If date, accept it
        f_date = s_date
    elif isinstance(s_date, str):
        # If string, try to parse a YYYY-MM-DD
        f_date = datetime.strptime(s_date, "%Y-%m-%d").date()
    else:
        # Otherwise use today's date
        f_date = date.today()

    # Extract the components from the date
    year = f_date.year
    month = f_date.month
    day = f_date.day
    dayofweek = day_of_week(year, month, day)

    #die "Need to specify year, month and day" unless $y and $m and $d;

    # Calculate some values in Julian date
    days = date_to_days(year, month, day)
    easterm, easterd = get_easter(year)
    easterday = date_to_days(year, easterm, easterd)

    # Collect possible feasts for the day.
    # This list will be filtered as we go along.
    possibles = []

    # "The Church Year consists of two cycles of feasts and holy days: one is
    #  dependent upon the movable date of the Sunday of the Resurrection or
    #  Easter Day; the other, upon the fixed date of December 25, the Feast
    #  of our Lord's Nativity or Christmas Day."
    easter_point = days-easterday
    christmas_point = 0

    # We will store the amount of time until (-ve) or since (+ve) Christmas in
    # christmas_point. Let's make the cut-off date the end of February,
    # since we'll be dealing with Easter-based dates after that, and it
    # avoids the problems of considering leap years.
    if month>2:
        christmas_point = days - date_to_days(year, 12, 25)
    else:
        christmas_point = days - date_to_days(year-1, 12, 25)

    # First, figure out the season.
    season = ''
    weekno = None

    advent_sunday = get_advent_sunday(year)

    # Break up the liturgical year into seasons, starting at Advent
    # Set weekno=0 to disable week numbers for that season
    if christmas_point >= advent_sunday and christmas_point <= -1:
        season = 'Advent'
        season_url = 'https://en.wikipedia.org/wiki/Advent'
        weekno = 1 + (christmas_point-advent_sunday) // 7
    elif christmas_point >= 0 and christmas_point <= 11:
        # The Twelve Days of Christmas.
        season = 'Christmas'
        season_url = 'https://en.wikipedia.org/wiki/Christmastide'
        weekno = 1 + (christmas_point - dayofweek) // 7
    elif christmas_point >= 12 and christmas_point < 40:
        season = 'Epiphany'
        season_url = 'https://en.wikipedia.org/wiki/Epiphany_season'
        weekno = 1 + (christmas_point-12-dayofweek) // 7
    elif christmas_point >= 40 and easter_point <= -71:
        # Period of Ordinary Time after Epiphany
        season = 'Ordinary Time'
        season_url = 'https://en.wikipedia.org/wiki/Ordinary_Time'
        weekno = 1 + (christmas_point - 47) // 7
    elif easter_point > -71 and easter_point <= -47:
        season = 'before Lent'
        season_url = 'https://en.wikipedia.org/wiki/Lent'
        weekno = (easter_point + 47 - dayofweek) // 7
    elif easter_point > -47 and easter_point < -7:
        season = 'Lent'
        season_url = 'https://en.wikipedia.org/wiki/Lent'
        weekno = (easter_point+50-dayofweek) // 7
    elif easter_point >= -7 and easter_point < 0:
        season = 'Holy Week'
        season_url = 'https://en.wikipedia.org/wiki/Holy_Week'
        weekno = 0
    elif easter_point >= 0 and easter_point < 49:
        season = 'Easter'
        season_url = 'https://en.wikipedia.org/wiki/Eastertide'
        weekno = 1+ easter_point // 7
    elif easter_point >= 49 and easter_point < 56:
        # Period of Ordinary Time after Pentecost
        season = 'Pentecost'
        season_url = 'https://en.wikipedia.org/wiki/Ordinary_Time'
        weekno = 0
    elif christmas_point >= advent_sunday -28 and christmas_point < advent_sunday:
        # "Before Advent" weeks
        season = 'before Advent'
        season_url = ''
        weekno = (christmas_point - advent_sunday) // 7
    else:
        # Period of Ordinary Time after Pentecost
        season = 'Trinity'
        season_url = 'https://en.wikipedia.org/wiki/Ordinary_Time'
        weekno = (easter_point - 56 - dayofweek) // 7
    weekno = int(weekno) if int(weekno) != 0 else None

    # Now, look for feasts.
    feasts_from_easter    = lookup_feast(easter_point)
    feasts_from_christmas = lookup_feast(10000+100*month+day)

    if feasts_from_easter:
        possibles.extend(feasts_from_easter)

    if feasts_from_christmas:
        possibles.extend(feasts_from_christmas)

    # Check for feasts defined as Nth Sunday of a month
    if dayofweek == 0:  # Only check on Sundays
        sunday_num = get_sunday_occurrence(year, month, day)
        nth_sunday_feast = lookup_nth_sunday_feast(sunday_num, month)
        if nth_sunday_feast:
            possibles.append(nth_sunday_feast)

    # Maybe transferred from yesterday.
    # Call recursively to look for yesterday feast and push to possibles
    if transferred is False:
        yestery, yesterm, yesterd = add_delta_days(days-1)
        transferred_feast = liturgical_calendar(s_date=f"{yestery}-{yesterm}-{yesterd}", transferred=True)

        if transferred_feast:
            transferred_feast['name'] = transferred_feast['name'] + ' (transferred)'
            # Only Festivals (prec=7) and Principal Feasts/Holy Days (prec=9) can be transferred
            # Lesser Festivals (prec=4), Commemorations (prec=3), and Sundays (prec=5) cannot
            if transferred_feast['prec'] >= 7:
                possibles.append(transferred_feast)

    # Handle Sundays. Every Sunday has some designation.
    # weekno increments on a Sunday, so normally it can never be less than 1 on a Sunday
    # except for seasons like Holy Week which don't have numbered Sundays, where weekno=None
    if weekno and dayofweek == 0:
        possibles.append({ 'prec': 5, 'type': 'Sunday', 'name': sunday_name(season, weekno)})

        # Special Sundays. Use prec 8 here so they have the ability to transfer other feasts
        # e.g. Advent Sunday sometimes transfers St Andrew
        # https://github.com/liturgical-app/liturgical-calendar/issues/64
        if christmas_point == advent_sunday:
            possibles.append({ 'prec': 8, 'type': 'Sunday', 'name': "Advent Sunday",'colour': 'purple' })
        elif christmas_point == advent_sunday-7:
            possibles.append({ 'prec': 8, 'type': 'Sunday', 'name': "Christ the King", 'colour': 'white' })
        elif christmas_point == advent_sunday-21:
            possibles.append({ 'prec': 8, 'type': 'Sunday', 'name': "Remembrance Sunday", 'colour': 'red' })

    # So, which event takes priority?
    # Sort possibles by precedence, highest first. This ensures the most important feast is considered.
    possibles = sorted(possibles, key=lambda x: x['prec'], reverse=True)

    if transferred:
        # If two feasts coincided today, we were asked to find
        # the one which got transferred.
        # But Sundays don't get transferred!
        try:
            if possibles[0] and possibles[0]['prec'] == 5:
                return None
            return possibles[1]
        except IndexError:
            return None

    # Get highest priority feast from the sorted list
    try:
        result = possibles.pop(0)
    except IndexError:
        result = { 'name': '', 'prec': 1 }

    # Render a Week name with or without number
    # Negative numbers are "before" weeks
    if weekno and weekno > 0:
        week = f"{season} {weekno}"
    elif weekno and weekno < -1:
        weekno = abs(weekno)
        week = f"{weekno} {season}"
    elif weekno and weekno == -1:
        week = f"Sunday next {season}"
    else:
        week = season

    # Append season info regardless
    result['season'] = season
    result['season_url'] = season_url
    result['week'] = week
    result['date'] = f_date

    # Support for Refreshment Sundays, which are rose
    if result['name'] == 'Advent 3':
        result['colour'] = 'rose'
        result['name'] = 'Gaudete Sunday'
        result['url'] = 'https://en.wikipedia.org/wiki/Gaudete_Sunday'
    elif result['name'] == 'Lent 4':
        result['colour'] = 'rose'
        result['name'] = 'Laetare Sunday'
        result['url'] = 'https://en.wikipedia.org/wiki/Laetare_Sunday'

    # If no colour is already set...
    if result.get('colour') is None:
        # If the priority is higher than a Lesser Festival, but not a Sunday...
        if result['prec'] > 4 and result['prec'] != 5:
            # It's a feast day.
            # Feasts are generally white, unless marked differently.
            # But martyrs are red
            if result.get('martyr'):
                result['colour'] = 'red'
            else:
                result['colour'] = 'white'
        else:
            # Not a feast day.
            # Set a default colour for the season
            if season == 'Advent':
                result['colour'] = 'purple'
            elif season == 'Christmas':
                result['colour'] = 'white'
            elif season == 'Epiphany':
                result['colour'] = 'white'
            elif season == 'Lent':
                result['colour'] = 'purple'
            elif season == 'Holy Week':
                result['colour'] = 'red'
            elif season == 'Easter':
                result['colour'] = 'white'
            else:
                # The great fallback:
                result['colour'] = 'green'

    # Set colour code
    result['colourcode'] = colour_code(result['colour'])
    result['colourcode_rgbw'] = colour_code_rgbw(result['colour'])

    # Ember days
    result['ember'] = 0
    # Observed on the Wednesdays, Fridays and Saturdays within the weeks before:
    if dayofweek in [3, 5, 6]:
        # - the Third Sunday of Advent
        # - the Second Sunday of Lent
        if result['week'] in ['Advent 2', 'Lent 1']:
            result['ember'] = 1
        # - the Sunday nearest to 29 June (179 days before Christmas, ±3 days to catch the nearest Sunday, -4 to catch Wednesday, -1 to limit to Saturday)
        elif christmas_point in range(-186, -176):
            result['ember'] = 1
        # - the Sunday nearest to 29 September (87 days before Christmas ±3 days to catch the nearest Sunday, -4 to catch Wednesday, -1 to limit to Saturday)
        elif christmas_point in range(-94, -85):
            result['ember'] = 1

    # Finally add all the remaining feasts as an additional field
    # This still needs to be filtered
    # If today is a Principal Feast or Holy Day, no other observations are made
    # If today is a Festival, other observations may be transferred
    # Otherwise, include all remaining possible feasts as additional observations
    if result['prec'] < 7:
        result['additional'] = possibles

    return result

def main():
    """
    Display liturgical info to a human user
    """

    # Read in args
    if len(sys.argv) > 1:
        mydate = sys.argv[1]
    else:
        mydate = None

    info = liturgical_calendar(mydate)
    for key, value in info.items():
        print(key, ':', value)

if __name__ == '__main__':
    main()
