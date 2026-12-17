"""Contact sheet: blender -b --factory-startup --python sheet.py -- out.png [--cols 5] img1.png img2.png ...  (tiles at half size)"""
import bpy, sys, numpy as np
a = sys.argv[sys.argv.index("--") + 1:]
out = a[0]; a = a[1:]
cols = 5
if a and a[0] == "--cols":
    cols = int(a[1]); a = a[2:]
tiles = []
for p in a:
    im = bpy.data.images.load(p); w, h = im.size
    im.scale(w // 2, h // 2)
    tiles.append(np.array(im.pixels[:], dtype=np.float32).reshape(h // 2, w // 2, 4))
H = max(t.shape[0] for t in tiles); Wt = max(t.shape[1] for t in tiles)
tiles = [np.pad(t, ((H - t.shape[0], 6), (0, Wt - t.shape[1] + 6), (0, 0)), constant_values=1) for t in tiles]
while len(tiles) % cols:
    tiles.append(np.ones_like(tiles[0]))
rows = [np.concatenate(tiles[i:i + cols], axis=1) for i in range(0, len(tiles), cols)]
sheet = np.concatenate(rows[::-1], axis=0)
img = bpy.data.images.new("sheet", sheet.shape[1], sheet.shape[0])
img.pixels.foreach_set(sheet.ravel()); img.filepath_raw = out; img.file_format = "PNG"; img.save()
print("SHEET_OK", out)
