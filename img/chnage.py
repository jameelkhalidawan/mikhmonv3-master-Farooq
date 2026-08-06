from PIL import Image
import os

def resize_to_png(input_path, width, height):
    try:
        with Image.open(input_path) as img:
            # Preserve transparency if present
            if img.mode not in ("RGBA", "LA"):
                img = img.convert("RGBA")

            # Resize
            resized = img.resize((width, height), Image.Resampling.LANCZOS)

            # Output filename (.png regardless of input)
            output_path = os.path.splitext(input_path)[0] + ".png"

            # Save as PNG
            resized.save(output_path, "PNG")

            print(f"✓ Saved: {output_path}")

    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    image_path = input("Enter image path: ").strip('"')
    width = int(input("Enter width: "))
    height = int(input("Enter height: "))

    resize_to_png(image_path, width, height)