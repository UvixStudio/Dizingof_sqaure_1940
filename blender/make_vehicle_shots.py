"""One picture of every vehicle in the square (each kind in each colour), for the showcase page, plus list.json. Reads the .blend, saves nothing in it.
blender -b blender/kikar_1940.blend -P blender/make_vehicle_shots.py"""
import bpy, json, math, os, re
from mathutils import Vector

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "preview", "showcase-vehicles", "renders")
ORDER = ("car_bus_city", "car_bus", "car_sedan", "car_coupe", "car_van", "car_truck", "car_cart")
scene = bpy.context.scene
everything = list(scene.collection.all_objects)

floor_mesh = bpy.data.meshes.new("floor")
floor_mesh.from_pydata([(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)], [], [(0, 1, 2, 3)])
floor = bpy.data.objects.new("floor", floor_mesh)
paper = bpy.data.materials.new("paper")
paper.use_nodes = True
paper.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.62, .55, .42, 1)
paper.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .95
floor_mesh.materials.append(paper)
scene.collection.objects.link(floor)
cam = bpy.data.objects.new("show", bpy.data.cameras.new("show"))
cam.data.lens = 60
scene.collection.objects.link(cam)
scene.camera = cam
r = scene.render
r.resolution_x, r.resolution_y, r.resolution_percentage = 960, 640, 100
r.image_settings.file_format = "JPEG"
r.image_settings.quality = 90
os.makedirs(OUT, exist_ok=True)

found = {}                                                      # (kind, paint) -> its objects
for o in everything:
    kind = re.sub(r"\.\d+$", "", o.name)
    if o.parent is None and kind in ORDER:
        names = sorted(m.material.name for m in o.material_slots if m.material) if o.type == "MESH" else []
        paint = next((n for n in names if n.startswith(("car_", "bus_")) and n not in ("car_light", "car_red")), "")
        found.setdefault((kind, paint), []).append(o)
listed = []
for n, (kind, paint) in enumerate(sorted(found, key=lambda k: (ORDER.index(k[0]), k[1])), 1):
    car = found[(kind, paint)][0]
    own = {car, *car.children_recursive}
    for o in everything:
        if o.type not in ("LIGHT", "CAMERA"):
            o.hide_render = o not in own
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in own if o.type == "MESH" for c in o.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    mid, size = (lo + hi) / 2, (hi - lo).length
    floor.location = (mid.x, mid.y, lo.z - .005)
    axes = car.matrix_world.to_3x3()
    ahead, side = (axes @ Vector((1, 0, 0))).normalized(), (axes @ Vector((0, 1, 0))).normalized()
    if side.dot(Vector((-.94, -.34, 0))) < 0:                      # the side the sun (west south west) lights
        side = -side
    way = (ahead * .75 + side * .66).normalized()
    cam.location = mid + way * size * (1.75 if size > 4.5 else 2.35) + Vector((0, 0, size * (.42 if size > 4.5 else .95)))
    cam.rotation_euler = (mid - cam.location).to_track_quat("-Z", "Y").to_euler()
    name = "v%02d.jpg" % n
    r.filepath = os.path.join(OUT, name)
    bpy.ops.render.render(write_still=True)
    listed.append({"file": name, "kind": kind, "paint": paint, "count": len(found[(kind, paint)])})
    print("SHOT", name, kind, paint, len(found[(kind, paint)]), flush=True)
with open(os.path.join(OUT, "list.json"), "w", encoding="utf-8") as f:
    json.dump(listed, f, indent=1)
