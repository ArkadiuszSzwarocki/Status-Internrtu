from PIL import Image, ImageDraw

class IconGenerator:
    """
    Generator dynamicznych ikon stanu połączenia dla zasobnika systemowego.
    """
    @staticmethod
    def create_status_icon(is_connected: bool, width: int = 64, height: int = 64) -> Image.Image:
        image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)

        # Kolor wskaźnika: zielony przy sukcesie, czerwony przy błędzie
        fill_color = (46, 204, 113, 255) if is_connected else (231, 76, 60, 255)
        border_color = (255, 255, 255, 255)
        
        # Zewnętrzny okrąg ze stałą ramką
        draw.ellipse((4, 4, width - 4, height - 4), fill=fill_color, outline=border_color, width=4)
        
        # Wewnętrzny symbol 'T' dla Technicolor
        text_color = (255, 255, 255, 255)
        draw.rectangle([24, 18, 40, 24], fill=text_color)
        draw.rectangle([29, 24, 35, 46], fill=text_color)

        return image
