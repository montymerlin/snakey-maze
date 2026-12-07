---
slug: snakey-maze
status: archived
archived: 2026-12-07
era: 2019-12 (University of Bristol, year 2)
org: university-of-bristol
unit: "EMAT10007 Introduction to Computer Programming, 2019/20"
contains: game (restored 2026), browser build, versions v3–v11, reports
public: https://github.com/montymerlin/snakey-maze
---

# Snakey Maze

**[Play it in your browser →](https://montymerlin.github.io/snakey-maze/)** Click the game, then steer with the arrow keys.

A maze game in Python and pygame that Monty Bryant wrote in December 2019 for **EMAT10007 *Introduction to Computer Programming*** at the **University of Bristol**. You steer a snake through five maze levels to the gold "snake hole" at each one's exit; white strips speed you up. It was the unit's final project, and the surviving code was restored to running order, and ported to the browser, in December 2026. The 2019 versions are replayed in this repo as dated commits (see [History](#history)).

## Screenshots

Taken from a full playthrough of the restored game. A perfect run takes about 44 seconds.

| | |
|---|---|
| ![Level 1, The Basics: the snake turns up through the gap in the wall, crossing the white speed strip](screenshots/level-1.png) | ![Level 2, Tight Speedy Sqeeze: a long corridor to a narrow shaft up to the exit](screenshots/level-2.png) |
| **Level 1: The Basics** | **Level 2: Tight Speedy Sqeeze** |
| ![Level 3, A Little More Tricky: a staircase of turns up to the exit](screenshots/level-3.png) | ![Level 4, Inside The Box: a scatter of blocks; the snake leaves through the bottom edge and comes back in at the top](screenshots/level-4.png) |
| **Level 3: A Little More Tricky** | **Level 4: Inside The Box**, where the way out is off the bottom edge and back in at the top |
| ![Final Level, Very Hard: a spiral from the centre out, then down the left side to the exit](screenshots/level-5.png) | ![End screen: You escaped Snakey Maze! with the time](screenshots/end.png) |
| **Final Level: Very Hard**, a spiral from the centre | **The end screen** (added in 2026) |

## The unit

EMAT10007 *Introduction to Computer Programming* was a 10-credit Python unit from Engineering Mathematics, taught in the first term of 2019/20. Monty took it as an Open Unit in the second year of his Management with Innovation degree, alongside *Human-Computer Interaction*. It had two assignments:

- **Assignment 1, a Caesar cipher** (20%), submitted on 15 November 2019. Its report is in [`unit/`](unit/2019-11_caesar-cipher-program-report.md); the code did not survive.
- **Assignment 2, Snakey Maze** (60%), submitted on the morning of 16 December 2019, under an hour before the deadline.

## How it was built

| File | Date | What it shows |
|---|---|---|
| `versions/v3.py` | 2 Dec 2019 | **"Don't Get Snaked!"**, an 800×500 window with a snake and a trail |
| `v5.py`, `v6.py` | 2–4 Dec | Code split into sections (variables, classes, functions); the head rotates; a bigger window |
| `v7.py`, `v8.py`, `v9.py` | 5 Dec | Walls from a level map of strings; speed strips |
| `v11.py` | 9 Dec | Renamed **Snakey Maze**: five levels, level titles, a timer, a display font |

`v4` and `v10` are missing. The level maps are strings, one per row: `0` is a wall, `S` a speed strip, `E` the exit, an idea adapted from pygame's *Rect Collision Response* example. For a while the trail couldn't be cleared, because it was drawn straight onto the screen rather than as sprites; by v11 the trail simply became the snake's body.

### What the submitted version had that v11 doesn't

The [final report](report/2019-12_snakey-maze-program-report-final.md) describes the game as submitted a week after `v11.py`. It added:

- graphical images on the maps, including the snake hole;
- a name-entry box at the start, built in pygame because importing Tkinter crashed the laptop every time;
- a high-score file of names and times;
- `sys.exit()` after `pygame.quit()`, to stop the errors on closing the window;
- a crash that clears the trail and reloads the map, after playtesters found old trails confusing. The [draft report](report/2019-12_snakey-maze-program-report-draft.md) tried a dark border round the head first.

The submitted zip is lost, and the original snake-head image with it.

## The 2026 restoration

`game/main.py` is `v11.py` with the smallest changes needed to run, each marked `# 2026 fix`, `# 2026 restore` or `# 2026 addition` in the code:

1. **`head.png` redrawn.** `game/make_head.py` draws a 30-pixel snake head that faces up.
2. **A free font.** The 2019 font, Gota, has no known licence, so this copy uses [Righteous](https://fonts.google.com/specimen/Righteous) (SIL Open Font License, `OFL.txt`). A local `gota.otf` beside `main.py` is still used if present.
3. **Files load from the game's own folder**, so it runs from anywhere.
4. **`sys.exit()` on close**, the same fix made in 2019.
5. **Each level starts heading up.** The direction used to carry over, so level 4 opened with a crash.
6. **Level 5 starts in the middle of its spiral.** Every level started at bottom left, and on level 5 the exit was straight ahead, so the "Very Hard" final level was won in about a second. Level 5 first appears in `v11.py`.
7. **A crash clears the trail and redraws the map** (restored from the final report).
8. **An end screen** with the time, so the window doesn't just vanish after the last level.
9. **Fonts load once** instead of every frame.

The typos in the game's text ("Weclome", "Sqeeze") are the originals and stay.

### On the desktop

```bash
cd game && uv run --python 3.12 --with pygame python main.py
```

Or install pygame (`pip install -r game/requirements.txt`) and run `python game/main.py`.

### In a browser

`web/` holds a browser version built with [pygbag](https://pypi.org/project/pygbag/) 0.9.3, which runs pygame as WebAssembly. `web/main.py` is `game/main.py` turned into an async `main()` that yields to the browser once a frame; each change is marked `# web:`. Closing the tab ends the game, and the end screen offers "press any key to play again". `web/build/web/` is the built site: an `index.html` that loads pygbag's Python runtime from `pygame-web.github.io/cdn/0.9.3/`, plus the packed game. The `gh-pages` branch serves it at [montymerlin.github.io/snakey-maze](https://montymerlin.github.io/snakey-maze/).

To try a build locally, serve `web/build/web/` and open it at `127.0.0.1`; at `localhost`, pygbag assumes its own dev server on port 8000 and fails to load pygame.

```bash
python3 -m http.server 8063 --directory web/build/web
```

To rebuild after changing `web/main.py`, run `pygbag --build web`.

## History

This repo replays the surviving versions as commits. Each 2019 commit carries the saved time of its `versions/` file as its author date; the commit dates are the reconstruction in December 2026.

| Author date | Version | Change |
|---|---|---|
| 2 Dec 2019, 01:26 | v3 | *Don't Get Snaked!*: a snake head that leaves a trail |
| 2 Dec 2019, 02:21 | v5 | Code split into sections; the head rotates |
| 4 Dec 2019, 02:33 | v6 | A Player class and a bigger window |
| 5 Dec 2019, 21:36 | v7 | Walls built from level maps written as strings |
| 5 Dec 2019, 21:34 | v8 | Classes tidied; the trail still won't clear |
| 5 Dec 2019, 22:34 | v9 | Speed strips; levels in a list |
| 9 Dec 2019, 23:59 | v11 | Renamed *Snakey Maze*: five levels, titles, a timer, a display font |
| Dec 2026 | | Restored to running order |
| Dec 2026 | | This README, the versions as found, the reports and screenshots |
| Dec 2026 | | The browser version (`web/`) |

`v7.py` was last saved two minutes after `v8.py`, so their dates run backwards; the commits keep version order. The versions come from an old laptop's backup, and the reports from Google Docs.
