from page import build_page

# Try a birthday here, for example "2004-05-17". Online, it comes from the address: ?birthday=2004-05-17
ARGS = {"birth_date": None}

with open("page.html", "w", encoding="utf-8") as file:
    file.write(build_page(ARGS))

print("Now open page.html in your browser")
