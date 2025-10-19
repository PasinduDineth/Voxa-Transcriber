"""
Create a simple icon for the Video Transcriber app
This creates a basic ICO file if PIL/Pillow is available
"""

try:
    from PIL import Image, ImageDraw, ImageFont
    import os
    
    # Create a 256x256 image with a gradient background
    size = 256
    img = Image.new('RGB', (size, size), color='#2C3E50')
    draw = ImageDraw.Draw(img)
    
    # Draw a simple microphone icon representation
    # Circle for mic head
    mic_x, mic_y = size // 2, size // 3
    mic_radius = 40
    draw.ellipse(
        [mic_x - mic_radius, mic_y - mic_radius, mic_x + mic_radius, mic_y + mic_radius],
        fill='#E74C3C',
        outline='#C0392B',
        width=5
    )
    
    # Mic body
    body_width = 30
    body_height = 60
    draw.rectangle(
        [mic_x - body_width//2, mic_y + mic_radius - 10, 
         mic_x + body_width//2, mic_y + mic_radius + body_height],
        fill='#E74C3C',
        outline='#C0392B',
        width=5
    )
    
    # Mic stand
    stand_y = mic_y + mic_radius + body_height
    draw.rectangle(
        [mic_x - 3, stand_y, mic_x + 3, stand_y + 40],
        fill='#BDC3C7',
        outline='#95A5A6',
        width=2
    )
    
    # Base
    draw.ellipse(
        [mic_x - 35, stand_y + 35, mic_x + 35, stand_y + 50],
        fill='#BDC3C7',
        outline='#95A5A6',
        width=2
    )
    
    # Save as ICO
    icon_path = 'icon.ico'
    img.save(icon_path, format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
    print(f"✓ Icon created successfully: {icon_path}")
    print("  Icon features a microphone design representing audio transcription")
    
except ImportError:
    print("Pillow not installed. Creating a placeholder...")
    print("The app will build without a custom icon.")
    print("\nTo create a proper icon, install Pillow:")
    print("  pip install Pillow")
    print("  python create_icon.py")
except Exception as e:
    print(f"Error creating icon: {e}")
    print("The app will build without a custom icon.")
