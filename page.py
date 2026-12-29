from datetime import date

from data import get_distances
from parts.birthday import birthday
from parts.by_plane import by_plane
from parts.days_flying import days_flying
from parts.distance import distance
from parts.light_time import light_time
from parts.voyager2 import voyager2


# args is a dictionary with what the visitor chose: {"birth_date": "2004-05-17"}
# birth_date is None if they didn't choose one yet
def build_page(args):
    today = date.today().isoformat()    # for example "2027-01-06"
    voyager1 = get_distances("voyager1.csv")
    voyager2_distances = get_distances("voyager2.csv")
    km = voyager1[today]
    with open("style.css", encoding="utf-8") as file:
        style = file.read()

    return f"""<!DOCTYPE html>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<style>{style}</style>
<h1>Voyager 1: how far from home?</h1>
{distance(km)}
{light_time(km)}
{by_plane(km)}
{days_flying(today)}
{birthday(voyager1, args["birth_date"])}
{voyager2(voyager2_distances[today])}
"""
