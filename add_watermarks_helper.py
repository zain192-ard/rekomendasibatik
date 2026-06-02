import os
from PIL import Image, ImageDraw, ImageFont

WATERMARK_TEXT = "BATIK TANJUNG BUMI"
TEXT_COLOR = (255, 255, 255, 220)
TEXT_STROKE_COLOR = (255, 255, 255, 220)
TEXT_STROKE_WIDTH_RATIO = 0.05
ROTATION_ANGLE = 30

def add_watermark_to_file(image_path):
    try:
        source_image = Image.open(image_path)
        original_format = source_image.format
        base_image = source_image.convert("RGBA")
        width, height = base_image.size

        font_size = max(14, int(width * 0.07))

        font = None
        font_candidates = [
            "arialbd.ttf",
            "C:/Windows/Fonts/arialbd.ttf",
            "C:/Windows/Fonts/segoeuib.ttf",
            "arial.ttf",
            "C:/Windows/Fonts/arial.ttf",
            "C:/Windows/Fonts/segoeui.ttf"
        ]
        for font_path in font_candidates:
            try:
                font = ImageFont.truetype(font_path, font_size)
                break
            except Exception:
                continue
        if font is None:
            font = ImageFont.load_default()

        overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        draw_temp = ImageDraw.Draw(overlay)
        bbox = draw_temp.textbbox((0, 0), WATERMARK_TEXT, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        text_layer = Image.new("RGBA", (text_width, text_height), (0, 0, 0, 0))
        draw_text = ImageDraw.Draw(text_layer)
        stroke_width = max(1, int(font_size * TEXT_STROKE_WIDTH_RATIO))
        draw_text.text(
            (0, 0),
            WATERMARK_TEXT,
            font=font,
            fill=TEXT_COLOR,
            stroke_width=stroke_width,
            stroke_fill=TEXT_STROKE_COLOR,
        )
        rotated = text_layer.rotate(ROTATION_ANGLE, expand=True)

        step_x = max(int(rotated.width * 0.65), 40)
        step_y = max(int(rotated.height * 0.65), 30)

        row_index = 0
        for y in range(-rotated.height * 2, height + (rotated.height * 2), step_y):
            row_offset = (step_x // 2) if (row_index % 2) else 0
            for x in range(-rotated.width * 2, width + (rotated.width * 2), step_x):
                overlay.paste(rotated, (x + row_offset, y), rotated)
            row_index += 1

        result = Image.alpha_composite(base_image, overlay)

        if original_format and original_format.upper() == "PNG":
            result.save(image_path, "PNG")
        else:
            result.convert("RGB").save(image_path, "JPEG", quality=95)

        return True

    except Exception as e:
        print(f"Gagal menambahkan watermark: {e}")
        return False
