import svgwrite
from PIL import Image
import base64
import os


def image_to_base64(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode('utf-8')


def load_local_font(font_path="Lobster-Regular.ttf"):
    if os.path.exists(font_path):
        with open(font_path, "rb") as f:
            return base64.b64encode(f.read()).decode('utf-8')
    print(f"Шрифт {font_path} не найден, используется стандартный шрифт")
    return None


def create_svg_with_multiline_text(image_path, output_svg, lines_data,
                                   font_size=30, text_color="black"):
    if not os.path.exists(image_path):
        raise FileNotFoundError(f"Файл изображения {image_path} не найден")
    with Image.open(image_path) as img:
        width, height = img.size
    image_data = image_to_base64(image_path)
    font_data = load_local_font()
    dwg = svgwrite.Drawing(output_svg, size=(f"{width}px", f"{height}px"))
    if font_data:
        dwg.defs.add(dwg.style(f"""
            @font-face {{
                font-family: 'Lobster';
                src: url('data:font/truetype;base64,{font_data}') format('truetype');
                font-weight: normal;
                font-style: normal;
            }}
        """))
    dwg.add(dwg.image(
        href=f"data:image/jpeg;base64,{image_data}",
        insert=(0, 0),
        size=(f"{width}px", f"{height}px")
    ))
    for i, line_info in enumerate(lines_data, 1):
        text, top, left = line_info
        text_element = dwg.text(
            text,
            insert=(f"{left}px", f"{top}px"),
            fill=text_color,
            font_size=f"{font_size}px",
            font_family="Lobster, Arial, sans-serif",
            style="text-shadow: 2px 2px 4px rgba(255,255,255,0.7);"
        )
        dwg.add(text_element)
    dwg.save()
    print(f"SVG с текстом сохранен как {output_svg}")


user_lines = [
    (input("Заголовок:\t"), 64, 220),
    (input("Сила:\t"), 194, 280),
    (input("Скорость:\t"), 317, 357),
    (input("Ловкость:\t"), 430, 357),
    (input("Ум:\t"), 545, 257)
]

create_svg_with_multiline_text(
    image_path="reference.jpg",
    output_svg="from_Babulya.svg",
    lines_data=user_lines,
    font_size=40,
    text_color="black"
)
