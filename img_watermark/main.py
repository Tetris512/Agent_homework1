import os
import sys
import argparse
from PIL import Image, ImageDraw, ImageFont
import piexif
from datetime import datetime

# 支持的图片格式
SUPPORTED_FORMATS = ['.jpg', '.jpeg', '.png']

# 位置映射
POSITION_MAP = {
    'left_top': (0, 0),
    'center': 'center',
    'right_bottom': 'right_bottom'
}

def get_exif_datetime(img_path):
    try:
        exif_dict = piexif.load(img_path)
        dt_bytes = exif_dict['Exif'].get(piexif.ExifIFD.DateTimeOriginal)
        if dt_bytes:
            dt_str = dt_bytes.decode('utf-8')
            dt = datetime.strptime(dt_str, '%Y:%m:%d %H:%M:%S')
            return dt.strftime('%Y-%m-%d')
    except Exception as e:
        pass
    return None

def add_watermark(img_path, out_path, text, font_size, color, position):
    image = Image.open(img_path).convert('RGBA')
    txt_layer = Image.new('RGBA', image.size, (255,255,255,0))
    draw = ImageDraw.Draw(txt_layer)
    try:
        font = ImageFont.truetype('arial.ttf', font_size)
    except:
        font = ImageFont.load_default()
    text_size = draw.textsize(text, font=font)
    w, h = image.size
    if position == 'left_top':
        pos = (10, 10)
    elif position == 'center':
        pos = ((w - text_size[0]) // 2, (h - text_size[1]) // 2)
    elif position == 'right_bottom':
        pos = (w - text_size[0] - 10, h - text_size[1] - 10)
    else:
        pos = (10, 10)
    draw.text(pos, text, fill=color + (128,), font=font)
    watermarked = Image.alpha_composite(image, txt_layer)
    watermarked = watermarked.convert('RGB')
    watermarked.save(out_path)

def main():
    parser = argparse.ArgumentParser(description='图片批量添加EXIF拍摄时间水印')
    parser.add_argument('img_dir', help='图片文件夹路径')
    parser.add_argument('--font_size', type=int, default=32, help='字体大小')
    parser.add_argument('--color', type=str, default='255,0,0', help='字体颜色，格式如255,0,0')
    parser.add_argument('--position', type=str, choices=['left_top', 'center', 'right_bottom'], default='right_bottom', help='水印位置')
    args = parser.parse_args()

    img_dir = args.img_dir
    font_size = args.font_size
    color = tuple(map(int, args.color.split(',')))
    position = args.position

    out_dir = os.path.join(img_dir + '_watermark')
    os.makedirs(out_dir, exist_ok=True)

    for fname in os.listdir(img_dir):
        ext = os.path.splitext(fname)[1].lower()
        if ext in SUPPORTED_FORMATS:
            img_path = os.path.join(img_dir, fname)
            date_str = get_exif_datetime(img_path)
            if not date_str:
                print(f'{fname} 无法获取拍摄时间，跳过')
                continue
            out_path = os.path.join(out_dir, fname)
            add_watermark(img_path, out_path, date_str, font_size, color, position)
            print(f'已处理: {fname}')
    print('全部处理完成！')

if __name__ == '__main__':
    main()
