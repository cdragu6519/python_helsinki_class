from datetime import date

xmas_eve = date(2020, 12, 24)
midsummer = date(2020, 6, 20)


def is_it_weekend(my_date: date):
    weekday = my_date.isoweekday()
    return weekday == 6 or weekday == 7


xmas_eve = date(2020, 12, 24)
midsummer = date(2020, 6, 20)

print(is_it_weekend(xmas_eve))
print(is_it_weekend(midsummer))

my_date = date(2020, 12, 24)

weekday = my_date.isoweekday()

my_month = my_date.month

print("The day of the week:", weekday)
print("The month:", my_month)
