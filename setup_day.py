import argparse
import datetime
import os

import requests
from dotenv import load_dotenv

# Prefer the project settings when a shell still has an older session cookie.
load_dotenv(override=True)

GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
RESET = '\033[0m'

AOC_COOKIE = os.environ['AOC_COOKIE']   # Connection cookie from https://adventofcode.com/ ("session" cookie)
AUTHOR = os.environ['AUTHOR']           # Author name


def parse_arguments() -> tuple[int, int]:
    parser = argparse.ArgumentParser(description='Bootstrap an Advent of Code day directory and files.')
    parser.add_argument('values', nargs='*', metavar='YEAR_OR_DAY', help='Year (>= 1000) and day (1-24 or 1-12) in any order.')
    args = parser.parse_args()

    if len(args.values) > 2:
        parser.error('Provide at most two numeric arguments (year and day).')

    now = datetime.datetime.now()
    year = now.year
    day = now.day

    for raw_value in args.values:
        try:
            value = int(raw_value, 10)
        except ValueError:
            parser.error(f'Invalid numeric value: {raw_value}')

        if value >= 1000:
            year = value
        else:
            day = value

    max_day = 25 if year < 2025 else 12  # AoC since 2025 stop at day 12
    if not 1 <= day <= max_day:
        parser.error(f'Day must be between 1 and {max_day} for year {year}.')

    return year, day


year, day = parse_arguments()


# Create the folder for the year and/or day if they don't exist
year_directory = str(year)
if not os.path.exists(year_directory):
    os.mkdir(year_directory)

day_directory = f'{day:02d}'
if not os.path.exists(f'{year_directory}/{day_directory}'):
    os.mkdir(f'{year_directory}/{day_directory}')


# Download the input file
if not os.path.exists(f'{year_directory}/{day_directory}/input.txt'):
    url = f'https://adventofcode.com/{year}/day/{day}/input'
    r = requests.get(url=url, cookies={"session": AOC_COOKIE})

    if r.ok:
        with open(f"{year_directory}/{day_directory}/input.txt", "wb") as f:
            f.write(r.content)
        print(f'{GREEN}Downloaded input file for {year_directory}/{day_directory}{RESET}')
    else:
        print(
            f'{RED}' \
            f'Error getting input for day {day} of year {year} (Status code: {r.status_code})\n' \
            f'Message: "{r.text.strip()}" ' \
            f'(Maybe update the cookie in the .env file?)' \
            f'{RESET}'
        )
else:
    print(f'{YELLOW}File {year_directory}/{day_directory}/input.txt already exists, ignoring...{RESET}')

# Create python template
if not os.path.exists(f"{year_directory}/{day_directory}/code.py"):
    with open(f"{year_directory}/{day_directory}/code.py", "w") as f:
        with open('template.py', 'r') as template_file:
            template_content = template_file.read()
            f.write(template_content.replace("{year}", str(year)).replace("{day}", str(day)).replace("{author}", AUTHOR))
    print(f'{GREEN}Created template for {year_directory}/{day_directory}{RESET}')
else:
    print(f'{YELLOW}File {year_directory}/{day_directory}/code.py already exists, ignoring...{RESET}')
