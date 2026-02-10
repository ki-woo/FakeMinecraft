# pip install ursina
from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()
window.borderless = False
window.exit_button.enabled = False

blocks = [
    load_texture("assets/block/shindo.png"),  #0
    load_texture("assets/block/grass.png"), #1
    load_texture("assets/block/dirt.png"), #2
    load_texture("assets/block/stone.png"), #3
    load_texture("assets/block/bedrock.png"), #4
    load_texture("assets/block/bricks.png"), #5
    load_texture("assets/block/cobblestone.png"), #6
    load_texture("assets/block/plank.png"), #7
    load_texture("assets/block/sand.png"), #8
    load_texture("assets/block/ore.png") #9
]

block_id = 1

def input(key):
    global block_id

    if key.isdigit():
        block_id = int(key)
        hand.texture = blocks[block_id]


sky = Entity(
    parent = scene,
    model = "sphere",
    texture = load_texture("assets/sky.jpg"),
    scale = (500,500,-500)
)

hand = Entity(
    parent = camera.ui,
    model = "cube",
    texture = blocks[block_id],
    scale = 0.5,
    position = Vec2(0.75, -0.5),
    rotation = Vec3 (-30, -30, 0)
)


class Voxel(Button):
    def __init__(self, position = (0,0,0), texture = "brick"):
        super().__init__(
            parent = scene,
            position = position,
            model = "cube",
            origin_y = 0.5,
            texture = texture,
            color = color.color(0, 0, 1),
            scale = 1.0
            )
    
    def input(self, key):
        if self.hovered:
            if key == "right mouse down":
                Voxel(position = self.position + mouse.normal, texture = blocks[block_id])
            elif key == "left mouse down":
                destroy(self)


for z in range(20):
    for x in range(20):
        voxel = Voxel(position = (x,0,z), texture = blocks[1])

#EditorCamera()
player = FirstPersonController()

app.run()
