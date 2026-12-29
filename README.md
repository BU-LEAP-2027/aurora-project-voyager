# Voyager: how far from home?

Voyager 1 left Earth in 1977 and is now farther away than anything else people have made. Your page currently shows its distance in kilometers, but 26 billion kilometers is hard to wrap my head around... if only you could convert it to some other number that would demonstrate the scale... So your task is to make that number mean something (how many years would a plane need to get there?)!

**Run it:** right-click `make_page.py`, choose **Run**, then open `page.html` in your browser. How far is it today?

**Start with [GUIDE.md](GUIDE.md):** it shows you how to set up your team and how to finish a card.

## Must-do cards

Start with these! Each card is a task for your Kanban board: one pair works on one file. The files in `parts/` are already connected to the page, so as soon as your function returns some text, you will see it.

| Card | File | Done when |
|---|---|---|
| **Level 1.** How long does a message take? | `parts/light_time.py` | It shows the time in hours. In January 2027, it's a bit more than 24 |
| **Level 1.** How long would a plane need? | `parts/by_plane.py` | It shows how many years a passenger plane would need to reach Voyager 1 |
| **Level 2.** Make it look good | `style.css` | It's easy to read on a phone and it looks the way you want it to look |
| **Level 2.** How long has it been flying? | `parts/days_flying.py` | It shows how many days ago it left Earth |
| **Level 3.** How far was it on your birthday? | `parts/birthday.py` | The visitor picks a date and sees the distance. A date before 1977 doesn't crash the page |
| **Level 3.** Where is its twin? | `parts/voyager2.py` | It shows how far Voyager 2 is from Earth |
| **Level 3.** Test a teammate's part | `test_parts.py` | Every finished part has a test and all of them pass |

## Wow cards

Done with the must-do cards? Pick any of these in any order! For a new part, make a new file in `parts/`. Don't forget to import it and add it in `page.py`, or it won't show up.

| Card | How to start | Done when |
|---|---|---|
| See its path in 3D | `path.csv` has the real path of both, one point every 30 days, with the Sun at 0, 0, 0. Ask AI about three.js | You can turn it with the mouse |
| Fly along its path | After the 3D path: move a dot along it when the visitor picks a date | The visitor's birthday moves the spacecraft |
| Graph of the distance | Ask AI how to draw a line as an SVG picture | The line goes from 1977 to today and you can explain why it wiggles |
| The planets it met | Voyager 1 flew past Jupiter and Saturn. Search NASA's website for the two dates and write them in a `planets.csv` | The page shows both planets with the date Voyager 1 flew past them |
| The golden record | Voyager carries a golden record: a disc with greetings in 55 languages. Find some and note your source | The page shows a different greeting every time |
| Count up live | Ask AI for JavaScript. Two days in the csv give you the speed | The number grows while you watch |
| Your message to Voyager | Work out when it would arrive if you sent it now | The visitor types a message and sees the arrival time |

**The birthday form only works online,** because `page.html` on your laptop can't run your Python again. To try a birthday on your laptop, change `ARGS` in `make_page.py`. Online, it comes from the address: `?birthday=2004-05-17`.

**Where the numbers come from:** NASA JPL Horizons, downloaded on 2026-12-22. They stop at the end of 2030, so a later date won't work.
