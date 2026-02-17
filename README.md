# Minecraft Unstitcher
Unstitches old (pre-1.6.4) stitched Minecraft textures into individual sprites.

The sprites will be named as the "textureIndex" (i.e. the position in the stitched texture out of 256).

This makes porting older mods easier.


## Usage:

### Arguments:
- `--input`
- `-i`
  - The input stitched texture file

### Example:
```shell
py -3 main.py --input="MY_STITCHED_TEXTURE.png"
```

### Side notes:
The unstitched sprites will be dumped in the same directory as the stitched texture.


## Dependencies:
Python 3 (3.13)<br/>
[Pillow (12.1.1)](https://pypi.org/project/pillow/)
