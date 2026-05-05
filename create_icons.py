from PIL import Image, ImageDraw, ImageFont

def create_icon(size, filename):
    # Green background matching the app theme
    img = Image.new('RGB', (size, size), color='#1a7a4a')
    draw = ImageDraw.Draw(img)

    text = "TM"
    font_size = int(size * 0.38)

    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        try:
            font = ImageFont.truetype("Arial.ttf", font_size)
        except:
            try:
                font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", font_size)
            except:
                font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    x = (size - w) // 2
    y = (size - h) // 2 - bbox[1]

    draw.text((x, y), text, fill='white', font=font)
    img.save(filename, 'PNG')
    print(f"Created {filename} ({size}x{size})")

create_icon(192, 'icon-192.png')
create_icon(512, 'icon-512.png')
print("Icons created successfully!")
