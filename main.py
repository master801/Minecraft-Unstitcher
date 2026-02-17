#!/usr/bin/env python3
# File: main.py
# Created by: Master
# Date: 10/31/2025 at 11:21 AM

import os
import pathlib
import argparse

from PIL import Image


def unstitch_texture(path_texture_file: pathlib.Path, unstitch_dimension: int):
    if not path_texture_file.exists():
        print(f'File \"{path_texture_file}\" does not exist!')
        return

    fp_out_dir = pathlib.Path(path_texture_file.stem)
    if not fp_out_dir.exists():
        fp_out_dir.mkdir()
        pass
    else:
        if not fp_out_dir.is_dir():
            print(f'Cannot output due to \"{fp_out_dir}\" not being a directory?!')
            return
        pass

    with Image.open(path_texture_file) as image:
        for y in range(unstitch_dimension):
            for x in range(unstitch_dimension):
                with image.crop(
                    (
                        x * unstitch_dimension,
                        y * unstitch_dimension,
                        (x + 1) * unstitch_dimension,
                        (y + 1) * unstitch_dimension
                    )
                ) as unstitched:
                    fp_out = os.path.join(fp_out_dir, f'{path_texture_file.stem}_{str(x + y * unstitch_dimension)}.png')
                    if not os.path.exists(fp_out):
                        mode = 'x'
                        pass
                    else:
                        mode = 'w+'
                        pass
                    with open(fp_out, f'{mode}b') as io_unstitched:
                        unstitched.save(io_unstitched)
                        pass
                    pass
                continue
            continue
        pass
    return


def main():
    arg_parser = argparse.ArgumentParser()
    arg_parser.add_argument(
        '--input', '-i',
        dest='input',
        required=True
    )
    arg_parser.add_argument(
        '--dimension',
        dest='dimension',
        type=int,
        default=16,
        help='The texture\'s dimension. Do not use this if you are unsure.'
    )
    args = arg_parser.parse_args()
    del arg_parser

    unstitch_texture(
        pathlib.Path(args.input),
        args.dimension
    )
    return


if __name__ == '__main__':
    main()
    pass
