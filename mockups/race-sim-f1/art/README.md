# The circuit pictures

The circuit is an invented 16-turn track, 4.9 km, built in Blender (the `bpy` package, 5.3). No real circuit, team or sponsor is copied.

- `track.py`: the corners, as points and radii in metres.
- `scene.py`: the 3D scene: tarmac, kerbs, gravel, pit lane, grid, stands, floodlights, trees.
- `render.py`: `python render.py air 1 40 b`, `grid 1 64`, `red 1 48`, `top 1 40`. The numbers are the scale and the samples.
- `post.py ../img`: adds the glow and writes the `.webp` files.
- `export.py`: writes `../track.js`, the centre line as it falls on each picture.

`img/fist.webp` is a crop of `gallery/driver-night.webp`, with no sponsor or helmet in it.
