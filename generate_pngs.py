#!/usr/bin/env python3
"""
generate_pngs.py — SVGファビコンを 16/32/192px PNGに一括変換

実行: python ow-assets/generate_pngs.py
出力: favicon-<category>.png (32x32) を主としつつ、16/192 サイズも生成
"""
import os
import cairosvg

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CATEGORIES = ['executive', 'ops', 'master', 'dev']
SIZES = {
    '': 32,           # メイン (favicon-<cat>.png)
    '-16': 16,        # ブラウザタブ
    '-192': 192,      # PWA / モバイル
}


def convert(category):
    src = os.path.join(BASE_DIR, f'favicon-{category}.svg')
    if not os.path.exists(src):
        print(f'[ERR] {src} not found')
        return False
    with open(src, 'rb') as f:
        svg_bytes = f.read()
    for suffix, size in SIZES.items():
        dst = os.path.join(BASE_DIR, f'favicon-{category}{suffix}.png')
        cairosvg.svg2png(
            bytestring=svg_bytes,
            write_to=dst,
            output_width=size,
            output_height=size,
        )
        sz = os.path.getsize(dst)
        print(f'[OK]  favicon-{category}{suffix}.png ({size}x{size}, {sz} bytes)')
    return True


if __name__ == '__main__':
    for cat in CATEGORIES:
        convert(cat)
    print('Done.')
