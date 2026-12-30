# Make a new walk

You only need this to change the walk, the tables or the objects. The pictures of our two walks are already in `../data`.

```bash
pip install -r requirements.txt
bash setup.sh                                    # x2-perception, put next to this repo, and the walking policy from Hugging Face
python textures.py                               # wood and carpet
OBJECTS_SRC=/path/to/packs python objects.py     # the 53 things on the tables, see below
python walk.py out/walk.npz --stops 320          # 47 minutes of walking, under 3 minutes of computing, CPU only
python film.py out/walk.npz out/walk             # a picture every 2 seconds, and walk.json with the true answers
python video.py out/walk.npz out/walk 90 94 out/walk.mp4      # the video from the README (add CARPET=carpet_plain.png for its floor)
```

`CARPET=carpet_plain.png python stops.py out/walk.npz out/walk out/stops 10 75` takes the outside pictures of single stops that [TABLES.md](../TABLES.md) shows.

Then test on it: copy `out/walk` to `../data/mywalk` and pass `--walk data/mywalk` to `remember.py`.

- **Robot meshes.** Run `setup/fetch_x2_description.sh` in [x2-perception](https://github.com/meetsitaram/x2-perception). It needs AgiBot's X2_URDF v1.3.0 zip, which AgiBot no longer serves; that script's header explains the options.
- **Policy.** Our recorded walks used a later, unpublished checkpoint (iteration 39,000). The published one (23,000) walked all 320 stops here without a fall, but the pictures will not be identical to ours.
- **Objects.** `OBJECTS_SRC` needs two folders: `robocasa/`, one folder per kind of object (`apple/apple_0/model.xml` and so on) from [RoboCasa](https://github.com/robocasa/robocasa)'s asset download,
  and `scanned/`, a clone of [mujoco_scanned_objects](https://github.com/kevinzakka/mujoco_scanned_objects). "Not steady" warnings do not matter here: the objects are only looked at.
