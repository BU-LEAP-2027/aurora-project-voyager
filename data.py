import csv


# NASA's distances from Earth, one for every day until the end of 2030.
# It gives back a dictionary, where the key is the date and the value is the distance in km:
# {
#     "1977-09-06": 384972,
#     ...one line for every day
# }
def get_distances(file_name):
    distances = {}
    with open(file_name) as file:
        for row in csv.DictReader(file):
            distances[row["date"]] = int(row["distance_km"])
    return distances
