"""
Interactive ASCII Art to PNG Converter

This tool allows you to input ASCII art diagrams and converts them to PNG images.
It uses a monospace font to preserve the alignment of the ASCII art.
"""

import sys
import os
from PIL import Image, ImageDraw, ImageFont


def get_monospace_font(size=14):
    """Try to find a good monospace font on the system."""
    # List of common monospace fonts to try
    font_paths = [
        # Linux fonts
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
        "/usr/share/fonts/truetype/ubuntu/UbuntuMono-R.ttf",
        "/usr/share/fonts/truetype/freefont/FreeMono.ttf",
        "/usr/share/fonts/TTF/DejaVuSansMono.ttf",
        # macOS fonts
        "/System/Library/Fonts/Monaco.ttf",
        "/System/Library/Fonts/Menlo.ttc",
        "/Library/Fonts/Courier New.ttf",
        # Windows fonts
        "C:/Windows/Fonts/consola.ttf",
        "C:/Windows/Fonts/cour.ttf",
    ]
    
    for font_path in font_paths:
        if os.path.exists(font_path):
            try:
                return ImageFont.truetype(font_path, size)
            except Exception:
                continue
    
    # Fall back to default font
    print("Warning: Could not find a monospace TrueType font. Using default font.")
    return ImageFont.load_default()


def ascii_to_image(ascii_text, font_size=16, padding=20, bg_color="white", text_color="black"):
    """
    Convert ASCII art text to a PIL Image.
    
    Args:
        ascii_text: The ASCII art string
        font_size: Size of the monospace font
        padding: Padding around the image in pixels
        bg_color: Background color
        text_color: Text color
    
    Returns:
        PIL Image object
    """
    font = get_monospace_font(font_size)
    
    # Split text into lines
    lines = ascii_text.split('\n')
    
    # Remove empty lines at start and end
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    
    if not lines:
        raise ValueError("No content to convert!")
    
    # Calculate dimensions using getbbox for accurate measurements
    # Use a wide character to get consistent width
    bbox = font.getbbox("M")
    char_width = bbox[2] - bbox[0]
    char_height = bbox[3] - bbox[1]
    
    # Account for line spacing
    line_height = int(char_height * 1.2)
    
    # Find the maximum line length
    max_line_length = max(len(line) for line in lines)
    
    # Calculate image dimensions
    img_width = int(max_line_length * char_width) + (padding * 2)
    img_height = len(lines) * line_height + (padding * 2)
    
    # Create the image
    image = Image.new('RGB', (img_width, img_height), color=bg_color)
    draw = ImageDraw.Draw(image)
    
    # Draw each line
    y = padding
    for line in lines:
        draw.text((padding, y), line, font=font, fill=text_color)
        y += line_height
    
    return image


def get_multiline_input():
    """Get multi-line input from the user."""
    print("\n" + "=" * 80)
    print("ASCII ART TO PNG CONVERTER")
    print("=" * 80)
    print("\nPaste your ASCII art below.")
    print("Press Enter twice (empty line) when finished.")
    print("(Or press Ctrl+D on Linux/Mac, Ctrl+Z on Windows)")
    print("-" * 80)
    
    lines = []
    empty_line_count = 0
    try:
        while True:
            line = input()
            if not line.strip():
                empty_line_count += 1
                if empty_line_count >= 2:
                    # Remove trailing empty lines
                    while lines and not lines[-1].strip():
                        lines.pop()
                    break
            else:
                empty_line_count = 0
            lines.append(line)
    except EOFError:
        pass
    
    return '\n'.join(lines)


def main():
    """Main function to run the interactive converter."""
    print("\n" + "╔" + "═" * 78 + "╗")
    print("║" + " ASCII ART TO PNG CONVERTER ".center(78) + "║")
    print("╚" + "═" * 78 + "╝")
    
    while True:
        # Get ASCII art input
        ascii_art = get_multiline_input()
        
        if not ascii_art.strip():
            print("\nNo input provided. Exiting.")
            break
        
        # Show preview info
        lines = ascii_art.split('\n')
        print(f"\n✓ Received {len(lines)} lines of ASCII art")
        
        # Use default font size
        font_size = 16
        
        # Convert to image
        print("\nConverting to image...")
        try:
            image = ascii_to_image(ascii_art, font_size=font_size)
            print(f"✓ Image created: {image.width}x{image.height} pixels")
        except Exception as e:
            print(f"✗ Error creating image: {e}")
            continue
        
        # Get output filename
        print("\n" + "-" * 80)
        while True:
            output_path = input("Enter absolute path to save PNG (e.g., /path/to/image.png): ").strip()
            
            if not output_path:
                print("No path provided. Image not saved.")
                break
            
            # Ensure .png extension
            if not output_path.lower().endswith('.png'):
                output_path += '.png'
            
            # Check if path is absolute
            if not os.path.isabs(output_path):
                print("Please provide an absolute path (starting with /).")
                continue
            
            # Create directory if it doesn't exist
            output_dir = os.path.dirname(output_path)
            if output_dir and not os.path.exists(output_dir):
                try:
                    os.makedirs(output_dir)
                    print(f"✓ Created directory: {output_dir}")
                except Exception as e:
                    print(f"✗ Error creating directory: {e}")
                    continue
            
            # Save the image
            try:
                image.save(output_path)
                print(f"\n✓ Image saved successfully to:\n  {output_path}")
                break
            except Exception as e:
                print(f"✗ Error saving image: {e}")
                continue
        
        break
    
    print("\nDone!")


if __name__ == "__main__":
    main()
