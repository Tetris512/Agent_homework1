# 图片批量添加EXIF拍摄时间水印

## 依赖安装

```bash
pip install -r requirements.txt
```

## 使用方法

```bash
python main.py <图片文件夹路径> [--font_size 32] [--color 255,0,0] [--position left_top|center|right_bottom]
```

- `--font_size`：字体大小，默认32
- `--color`：字体颜色，格式如255,0,0，默认红色
- `--position`：水印位置，支持left_top、center、right_bottom，默认右下角

### 示例

```bash
python main.py ./test_imgs --font_size 40 --color 0,128,255 --position center
```

处理后图片会保存在`<原目录名>_watermark`子目录下。

## 注意事项
- 仅支持jpg/jpeg/png格式。
- 需图片有EXIF拍摄时间，否则跳过。
- 字体依赖系统字体arial.ttf，若报错可自行调整字体路径。
