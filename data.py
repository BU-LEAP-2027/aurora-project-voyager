import csv


# NASA's distances from Earth, one for every day until the end of 2030.
# Gives back a dictionary: {"1977-09-06": 384972, "1977-09-07": ...} in km
def get_distances(file_name):
    distances = {}
    with open(file_name) as file:
        for row in csv.DictReader(file):
            distances[row["date"]] = int(row["distance_km"])
    return distances
