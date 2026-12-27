"""Locate the live board for visual review, or validate a finished PNG."""
import argparse
from pathlib import Path
import re

skill = Path(__file__).resolve().parent.parent
project = skill.parent.parent
root = project if (project / '数据/Fagi-skill图形参考').is_dir() else Path.cwd()
sizes = {'wide': (2350, 1000), 'square': (1600, 1600), 'x': (2500, 1000)}
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('kind', nargs='?', choices=tuple(sizes))
parser.add_argument('file', nargs='?', type=Path)
parser.add_argument('--before', type=Path)
parser.add_argument('--box', help='left,top,right,bottom')
args = parser.parse_args()
if not any(vars(args).values()):
    board = Path.home() / '.config/fanfan-cover/board.txt'
    print('项目', root)
    print('如已指定 Pinterest 画板，请打开并目视核对收藏。')
    if board.is_file():
        from urllib.parse import urlsplit
        url = board.read_text(encoding='utf8').strip()
        host = urlsplit(url)
        if host.scheme == 'https' and host.hostname in ('pinterest.com', 'www.pinterest.com') and not host.username:
            print(url.split('?')[0].split('#')[0])
    for folder, pattern in [('数据/Fagi-skill图形参考', '*.png'),
                            ('交付/公众号封面', '*视觉设计师*V6.png')]:
        for path in sorted((root / folder).glob(pattern)):
            print(path.relative_to(root))
    raise SystemExit()
if not args.file or not args.kind or bool(args.before) != bool(args.box):
    parser.error('需要画布类型和文件。局部复核须同时提供 --before 和 --box')
size = sizes[args.kind]
from PIL import Image, ImageChops

with Image.open(args.file) as im:
    if im.format != 'PNG' or im.size != size or im.is_animated:
        parser.error(f'需要静态 PNG {size}，实际 {im.format} {im.size}')
    current = im.convert('RGBA')
if not current.getbbox() or all(lo == hi for lo, hi in current.getextrema()):
    parser.error('空白或纯色画面')
if args.before:
    if not re.fullmatch(r'\d+,\d+,\d+,\d+', args.box):
        parser.error('区域格式错误')
    l, t, r, b = map(int, args.box.split(','))
    if not (0 <= l < r <= size[0] and 0 <= t < b <= size[1]):
        parser.error('区域越界')
    with Image.open(args.before) as old:
        if old.size != size:
            parser.error('旧版尺寸不同')
        diff = ImageChops.difference(current, old.convert('RGBA'))
    boxes = [band.getbbox() for band in diff.split() if band.getbbox()]
    if not boxes:
        parser.error('未检测到变化')
    for x0, y0, x1, y1 in boxes:
        if x0 < l or y0 < t or x1 > r or y1 > b:
            parser.error('指定区域外也有改动')
    print('指定区域外像素一致')
print('PNG', *size, '请继续目视核字和检查缩略图')
