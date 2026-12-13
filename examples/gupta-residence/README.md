# Gupta Residence (48 M Joda, Sec-11): walkable furnished model

A five-storey house (stilt parking, U.G., first, second and third floors) built from the
Gamut Designs layout sheets dated 06/07/2026, fully furnished so you can walk through it
in Pascal's first-person **Walkthrough** mode.

![U.G. floor cutaway](preview-ug-floor.png)
![Walkthrough from the entrance](preview-walkthrough.png)

## What is in it

| Floor | Rooms |
|---|---|
| Stilt | Parking for 4 cars, toilet, lift, stair lobby, main and rear gates |
| U.G. and First (same plan) | 3 bedrooms with dressings, 3 toilets, lobby + dining + open kitchen, mandir, 2 balconies |
| Second | Master suite (dressing, walk-in wardrobe, toilet), powder toilet, double-height living/dining, kitchen, balcony, stair up to the third floor |
| Third | 3 bedrooms, family lounge overlooking the double-height dining, open pantry, 3 toilets, balconies |

90 walls, 50 doors, 27 windows, 52 rooms, a lift shaft, a dog-leg stair through every floor,
an internal duplex stair, a flat roof and about 150 furniture pieces written as parametric
three.js modules (`furniture.py`): beds, nightstands with lamps, wardrobes, sofas, dining sets,
TV units, kitchens, bathrooms, cars, plants, pendant lights and a mandir.

## Assumptions

- The drawings give no storey heights. The model uses 2.9 m for the stilt and 3.05 m floor to floor above it.
- Wall positions were read off the plans to within a few centimetres. Labelled room sizes match within about 5%.
- The stair to the terrace above the third floor is left out.

## Walk it

1. Install the local Pascal CLI (Node 22.23+): `npm install --global @pascal-app/cli`
2. Rebuild the scene with the Pascal MCP (no account needed):
   ```bash
   cd examples/gupta-residence
   npm install @modelcontextprotocol/client
   python3 gen.py                      # writes author-payload.json
   # create a project, then send the payload to author_scene:
   echo '[["create_project",{"name":"Gupta Residence"}]]' > calls.json && node batch.mjs calls.json out.json
   python3 -c "import json;a=json.load(open('author-payload.json'));pid=json.load(open('out.json'))[0]['v']['id'];json.dump([['load_scene',{'id':pid}],['author_scene',a]],open('calls.json','w'))"
   node batch.mjs calls.json out.json
   ```
   `batch.mjs` starts the MCP with `PASCAL_SERVER_SCRIPT_COMPILE=1`, which local furniture modules need.
3. `pascal editor`, open the project, and press the footprints button (Walkthrough). You start
   at the entrance in the stilt parking. WASD to walk, mouse to look, Esc to exit.

## Editing

Change a room or piece in `gen.py`, run it again, and send the payload with `"replace": true`
to `author_scene`. Pascal keeps element identities and any manual edits that do not overlap.
