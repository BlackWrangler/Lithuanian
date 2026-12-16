# lithuanian

Roman's Lithuanian vocabulary, published hourly from a Google Sheet to GitHub Pages so that Gemini can read it.

- https://blackwrangler.github.io/Lithuanian/words.txt
- https://blackwrangler.github.io/Lithuanian/words.csv
- https://blackwrangler.github.io/Lithuanian/words.html

Static pages in `pages/` are copied to the site as they are, e.g. https://blackwrangler.github.io/Lithuanian/workout.html (workout drills).

Data generation: `scripts/build.py` (one script; extend it for charts later).

## workout.html repeat timer

Off / 45 s / 90 s / 3 min per drill (one tap on a drill starts it; a phone notification says when time is up).
Why these lengths: repeating the same phrase gives quickly diminishing returns after roughly 5–10 good repetitions in one sitting (overlearning research, e.g. Rohrer & Taylor 2006), and spacing beats massing. With one or two short phrases, a repeat cycle (hear + say) is about 6–10 s, so 45 s ≈ 5 reps (warm-up, one phrase), 90 s ≈ 10 reps (default for two phrases), 3 min ≈ 20 reps (longer phrases or tasks without natural rests).
