import maya.cmds as cmds
import random

#---------------------------------
# Fractal Based Cube Wizard Mk VI
# By Tyler Murphy
#---------------------------------

def create_cube(*args):
    cmds.polyCube()

def create_cylinder(*args):
    cmds.polyCylinder()

def secret(*args):
    import webbrowser
    webbrowser.open("https://www.youtube.com/watch?v=xvFZjo5PgG0")

def Hello_There(*args):
    import webbrowser
    webbrowser.open("https://www.youtube.com/watch?v=6D9Uh6oeMlA")

def calculator(*args):
    import subprocess
    subprocess.Popen('calc.exe')


def fcw_mk_v(*args):

    RANDOMIZER = True

    cube_height_minimum = 5
    cube_height_maximum = 50

    # Validation
    if cube_height_minimum <= 0:
        cmds.warning("Minimum height invalid. Defaulting to 1.")
        cube_height_minimum = 1

    if cube_height_minimum >= cube_height_maximum:
        cmds.warning("Minimum height must be less than maximum.")
        cube_height_minimum = 1

    if cube_height_maximum > 50:
        cmds.warning("Maximum height cannot exceed 50.")
        cube_height_maximum = 50

    # Grid Settings
    grid_size = 25
    spacing = 1.25
    cube_size = 1.0

    cubes = []

    if RANDOMIZER:

        for x in range(grid_size):
            for z in range(grid_size):

                cube_height = random.randint(
                    cube_height_minimum,
                    cube_height_maximum
                )

                cube = cmds.polyCube(
                    w=cube_size,
                    h=cube_height,
                    d=cube_size
                )[0]

                cmds.move(
                    x * spacing,
                    cube_height / 2.0,
                    z * spacing,
                    cube
                )

                cubes.append(cube)

    else:

        for x in range(grid_size):
            for z in range(grid_size):

                cube = cmds.polyCube(
                    w=cube_size,
                    h=cube_size,
                    d=cube_size
                )[0]

                cmds.move(
                    x * spacing,
                    cube_size / 2.0,
                    z * spacing,
                    cube
                )

                cubes.append(cube)

    cmds.group(cubes, name="Fractal_Cube_Wizard_Mk_VI_#")

def Extra1(*args):
    #Your code goes here, cube by default.
    cmds.polyCube()
    
def Extra2(*args):
    #Your code goes here, cube by default.
    cmds.polyCube()

def Extra3(*args):
    #Your code goes here, cube by default.
    cmds.polyCube()
    
def Crash(*args):
    cmds.quit(force=True)
#---------------------------------
# UI
#---------------------------------

window_name = "Fractal_Cube_Wizard_Mk_VI"

if cmds.window(window_name, exists=True):
    cmds.deleteUI(window_name)

cmds.window(
    window_name,
    title="Fractal Cube Wizard Mk VI",
    widthHeight=(400, 300)
)

cmds.columnLayout(adjustableColumn=True)

cmds.button(
    label="Fractal Cube Wizard Mk VI",
    command=fcw_mk_v
)

cmds.separator(height=10)

cmds.button(
    label="Create Cube",
    command=create_cube
)

cmds.button(
    label="Create Cylinder",
    command=create_cylinder
)

cmds.button(
    label="Calculator",
    command=calculator
)

cmds.separator(height=10)

cmds.button(
    label="Super Secret Button",
    command=secret
)

cmds.button(
    label="Hello There",
    command=Hello_There
)

cmds.separator(height=10)

cmds.button(
    label="Your Button Here 1",
    command=Extra1
)

cmds.button(
    label="Your Button Here 2",
    command=Extra2
)

cmds.button(
    label="Your Button Here 3",
    command=Extra3
)

cmds.separator(height=10)

cmds.button(
    label="Crash",
    command=Crash
)
cmds.showWindow(window_name)