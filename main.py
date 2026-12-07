import pgzrun, random

WIDTH = 800
HEIGHT = 600
START_SPEED = 10
ITEMS = ["bag", "battery", "bottle", "chips"] #non recy

FINAL_LEVEL = 6
current_level =1

game_over = False
game_complete = False

items = []
animations = []

def draw():
    global items, current_level, game_complete, game_over
    screen.clear()
    screen.blit("bground", (0,0))
    if game_over:
        screen.draw.text("Sorry, you lost.", fontsize = 40, center = (400,300), color = "black")
    elif game_complete:
         screen.draw.text("Congratulations, you won!.", fontsize = 40, center = (400,300), color = "black")
    else:
        for item in items:
            item.draw()

def update():
    global items
    if len(items) == 0:
        items = make_items(current_level)

#Make items
#1. Get the options from items list - random.
#2. Create actors and add it to items list.
#3. Layout items - display them with equal spacing
#4. Animations - move the objects down.


def make_items(number_of_extra_items):
    items_to_create = get_option_to_create(number_of_extra_items)
    new_items = create_items(items_to_create)
    layout_items(new_items)
    animate_items(new_items)
    return new_items

def get_option_to_create(number_of_extra_items):
    items_to_create = ["paper"]
    for i in range(0, number_of_extra_items):
        option = random.choice(ITEMS)
        items_to_create.append(option)
    return items_to_create

def create_items(items_to_create):
    new_items = []
    for option in items_to_create:
        item = Actor(option)
        new_items.append(item)
    return new_items

def layout_items(new_items):
    gaps = len(new_items) + 1
    gapsize = WIDTH/gaps
    random.shuffle(new_items)
#enumerate is a built in function
    for index, item in enumerate(new_items):
        x = (index + 1) * gapsize
        item.x = x
        

def animate_items(new_items):
    pass

pgzrun.go()