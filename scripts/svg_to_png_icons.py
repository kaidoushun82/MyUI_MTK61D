from PIL import Image
import cairosvg

def convert_svg_to_image(svg_path):

    import io
    c = cairosvg.svg2png(url=svg_path, output_width=256, output_height=256)
    i = Image.open(io.BytesIO(c)).convert("RGBA")

    return i

def add_gradient(image, start=255, end=236):
    '''
    Gradient must be applied on rgb side by multiplying pixel values with gradient value.
    Up to down
    '''
    width, height = image.size
    for y in range(height):
        gradient_value = int(start + (end - start) * (y / height))
        for x in range(width):
            r, g, b, a = image.getpixel((x, y))
            r = int(r * gradient_value / 255)
            g = int(g * gradient_value / 255)
            b = int(b * gradient_value / 255)
            image.putpixel((x, y), (r, g, b, a))

    return image

def is_true_alpha(image):
    try:
        check_channel = image.getchannel('A').load()
    except:
        return False
    for y in range(image.height):
        for x in range(image.width):
            if check_channel[x,y] != 255:
                return True
    return False

def remove_unused_crop(image, only_w=False):
    i = image
    is_alpha = is_true_alpha(i)

    if is_alpha:
        check_channel = i.getchannel( 'A' ).load()
        by_perpixel = 1
        crop_start_vallue = 0
    else:   
        i = i.convert("RGB")
        check_channel = i.load()
        by_perpixel = 3
        crop_start_vallue = check_channel[0,0]

    start_x = 0

    for x in range(i.width):
        for y in range(i.height):
            if check_channel[i.width-1-x, i.height-1-y] != crop_start_vallue:
                start_x = i.width-1-x
                break    

    start_y = 0

    if only_w == False:
        for y in range(i.height):
            for x in range(i.width):
                if check_channel[i.width-1-x, i.height-1-y] != crop_start_vallue:
                    start_y = i.height-1-y
                    break

    end_x = i.width

    for x in range(i.width):
        for y in range(i.height):
            if check_channel[x, y] != crop_start_vallue:
                end_x = x+1
                break  

    end_y = i.height

    if only_w == False:
        for y in range(i.height):
            for x in range(i.width):
                if check_channel[x, y] != crop_start_vallue:
                    end_y = y+1
                    break  

    ic = i.crop((start_x, start_y, end_x, end_y))
    return ic

def fit_icon(icon, size):
    icon = icon.convert("RGBA")
    bbox = icon.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
    if bbox:
        icon = icon.crop(bbox)
    ratio = size / max(icon.size)
    new = (max(1, round(icon.width * ratio)), max(1, round(icon.height * ratio)))
    icon = icon.resize(new, Image.LANCZOS)
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    x = (size - icon.width) // 2
    y = (size - icon.height) // 2
    canvas.paste(icon, (x, y))
    return canvas

def add_stroke(image):
    # make a black image with the same size as the original image, same alpha values
    stroke_image = Image.new("RGBA", (image.width, image.height), (0, 0, 0, 0))
    stroke_pixels = stroke_image.load()
    for y in range(image.height):
        for x in range(image.width):
            _,_,_, a = image.getpixel((x, y))
            stroke_pixels[x, y] = (0, 0, 0, (255 if a > 120 else 0))  # make the stroke black with the same alpha as the original image

    new_image = Image.new("RGBA", (image.width + 2, image.height + 2), (0, 0, 0, 0))
    # paste stroke to 0,0, 0,1, 0,2, 1,0, 1,2, 2,0, 2,1, 2,2
    for dx in range(3):
        for dy in range(3):
            new_image.paste(stroke_image, (dx, dy), stroke_image)
    # paste original image to 1,1
    new_image.paste(image, (1, 1), image)

    return new_image

if __name__ == "__main__":
    import sys
    import os
    if len(sys.argv) < 2:
        print("Usage: python svg_to_png_icons.py <folder_path>")
        sys.exit(1)

    l = os.walk(sys.argv[1])

    for r, d, f in l:
        for file in f:
            if file.endswith(".svg"):
                svg_path = os.path.join(r, file)
                print(svg_path)
                i1 = convert_svg_to_image(svg_path)
                i2 = remove_unused_crop(i1)
                i3 = add_gradient(i2)
                if file.lower().find("bat") != -1:
                    # battery icon must be wider and have same height
                    # get scale factor to make height 22
                    scale_factor = 22 / i3.height
                    new_width = int(i3.width * scale_factor)
                    i4 = i3.resize((new_width, 22))
                else:
                    i4 = fit_icon(i3, 22)
                i4 = remove_unused_crop(i4, True)
                i5 = add_stroke(i4)
                i5.save(os.path.join(r, file.replace(".svg", ".png")))
                print(f"Saved PNG for {file}")