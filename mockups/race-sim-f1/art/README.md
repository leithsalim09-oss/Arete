# The circuit pictures

The circuit is an invented 16-turn track, 4.9 km, built in Blender (the `bpy` package, 5.3). No real circuit, team or sponsor is copied.

- `track.py`: the corners, as points and radii in metres.
- `scene.py`: the 3D scene: tarmac, kerbs, gravel, pit lane, grid, stands, floodlights, trees.
- `render.py`: `python render.py air 1 40 b`, `grid 1 64`, `red 1 48`, `top 1 40`. The numbers are the scale and the samples.
- `post.py ../img`: adds the glow and writes the `.webp` files.
- `wide.py`: the circuit for the simulator's screen, the picture for the Season page, and the circuit in numbers (`../world.js`), which the live drive is built from.
- `simulator.py`: the room, the rig, the cockpit and the steering wheel, as layers. Run `cockpit_fix.py` on the cockpit afterwards. The cockpit has the same lens as the camera in `../drive.js`, so change both together.
- `export.py`: writes the centre line as it falls on each picture (`../track.js`).

`../drive.js` is the live drive. It uses three.js 0.184, kept in `../vendor`.

`img/fist.webp` is a crop of `gallery/driver-night.webp`, with no sponsor or helmet in it.
