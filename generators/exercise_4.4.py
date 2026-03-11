def gen_secs():
    for i in range(60):
        yield i


def gen_minutes():
    for i in range(60):
        yield i


def gen_hours():
    for i in range(24):
        yield i


def gen_time():
    for i in gen_secs():
        for j in gen_minutes():
            for k in gen_hours():
                yield f"{k}:{j}:{i}"


def gen_years(start=2019):
    while True:
        yield start
        start += 1


def gen_months():
    for i in range(1, 13):
        yield i


def gen_days(month, leap_year=True):
    day_amount = 0
    if month in [1, 3, 5, 7, 8, 10, 12]:
        day_amount = 31
    elif month in [4, 6, 9, 11]:
        day_amount = 30
    elif leap_year:
        day_amount = 29
    else:
        day_amount = 28
    
    for i in range(1, day_amount + 1):
        yield i


def gen_date():
    for year in gen_years():
        for month in gen_months():
            leap_year = False
            if year % 4 == 0:
                leap_year = True
                if year % 100 == 0:
                    leap_year = False
                    if year % 400 == 0:
                        leap_year = True
            for day in gen_days(month, leap_year):
                for time in gen_time():
                    yield f"{day}:{month}:{year} {time}"


while True:
    index = 0
    for date in gen_date():
        if index % 1000000 == 0:
            print(date)
        index += 1