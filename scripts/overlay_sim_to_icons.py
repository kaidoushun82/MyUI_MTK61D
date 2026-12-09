from PIL import Image

def overlay_icon(big, tiny, top=False, left=False):
    new_img = big.copy()
    tiny_width = tiny.size[0]
    tiny_height = tiny.size[1]
    big_width = big.size[0]
    big_height = big.size[1]
    new_img.paste(tiny, (0 if left else big_width - tiny_width, 0 if top else big_height - tiny_height), tiny)

    return new_img

if __name__ == "__main__":
    import sys
    import os
    in_folder = sys.argv[1]
    out_folder = sys.argv[2]
    tiny_folder = sys.argv[3]
    mode = sys.argv[4]  # "sim" or "line"
    number = sys.argv[5]
    tiny_files = []
    for file in os.listdir(tiny_folder):
        if file.endswith(".png"):
            tiny_files.append(os.path.join(tiny_folder, file))
    for file in os.listdir(in_folder):
        if file.endswith(".png"):
            for tiny_file in tiny_files:
                if ((mode == "sim" and "sim" in tiny_file) or (mode == "line" and "line" in tiny_file)) and ("_"+number in tiny_file):
                    big = Image.open(os.path.join(in_folder, file))
                    tiny = Image.open(tiny_file)
                    new_img = overlay_icon(big, tiny, top=True if mode == "sim" else False, left=True if mode == "sim" else False)
                    new_img.save(os.path.join(out_folder, file))