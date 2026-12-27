# The circuit pictures

The circuit is an invented 16-turn track, 4.9 km, built in Blender (the `bpy` package, 5.3). No real circuit, team or sponsor is copied.

- `track.py`: the corners, as points and radii in metres.
- `scene.py`: the 3D scene: tarmac, kerbs, gravel, pit lane, grid, stands, floodlights, trees.
- `render.py`: `python render.py air 1 40 b`, `grid 1 64`, `red 1 48`, `top 1 40`. The numbers are the scale and the samples.
- `post.py ../img`: adds the glow and writes the `.webp` files.
- `wide.py`: the circuit for the simulator's screen, the picture for the Season page, and the circuit in numbers (`../world.js`), which the live drive is built from.
- `simulator.py`: the room, the rig, the cockpit and the steering wheel, as layers. Run `cockpit_fix.py` on the cockpit afterwards. The cockpit has the same lens as the camera in `../drive.js`, so change both together.
- `mirrors.py`: cuts the glass out of the cockpit's mirrors, last. The live drive draws the road behind there.
- `car.py`: the race car as numbers (`../car.js`). `tex.py`: the tarmac, grass, gravel and crowd. `garage.py`: one pit garage. Save its picture as `../img/garage.webp`.
- `finish.py` and `finish_post.py`: the car on the wet straight, for the result page.
- `export.py`: writes the centre line as it falls on each picture (`../track.js`).

`../drive.js` is the live drive. It uses three.js 0.184, kept in `../vendor`.

# The page

- `../race.js`: the page itself: picking, qualifying, the grid, the race, marking, the result.
- `../drivers.js`: the live app's drivers and ratings, their qualifying laps, race pace and dropped marks. A dropped mark costs 90 seconds in qualifying and three laps in the race. The road time counts as three quarters of the time allowed at the least, so rushing never pays.
- `../booklet.js`: the paper you flick through. `../covers.js` writes the date, time, marks and number of questions over `../covers/*.svg`, which are the real front pages (logo, serial number and barcode included) from the June 2025 Maths and Economics papers and the June 2023 Computer Science ones. The styles are at the end of `../sheet.css`. They stay in the private repo only.
- `../essay.js`: the AI that marks Economics essays, from the page's own link to Claude. No mark scheme is shown for them.
