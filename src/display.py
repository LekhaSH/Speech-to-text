import time
from PIL import Image, ImageDraw, ImageFont

try:
    import Adafruit_SSD1306
except Exception as e:
    Adafruit_SSD1306 = None

class OledDisplay:
    def __init__(self, width=128, height=64, i2c_address=0x3C, enabled=True):
        self.enabled = enabled and Adafruit_SSD1306 is not None
        self.width = width
        self.height = height
        self.font = ImageFont.load_default()
        self.disp = None
        if self.enabled:
            self.disp = Adafruit_SSD1306.SSD1306_128_64(rst=None, i2c_address=i2c_address)
            self.disp.begin()
            self.disp.clear()
            self.disp.display()
        self.image = Image.new("1", (self.width, self.height))
        self.draw = ImageDraw.Draw(self.image)

    def render_lines(self, lines):
        if not self.enabled:
            return
        self.draw.rectangle((0, 0, self.width, self.height), outline=0, fill=0)
        top = 0
        line_h = 12  # default font height ~11-12px
        for i, line in enumerate(lines):
            if top + line_h > self.height:
                break
            self.draw.text((0, top), line, font=self.font, fill=255)
            top += line_h
        self.disp.image(self.image)
        self.disp.display()

    def show_status(self, msg):
        self.render_lines([msg])

    def clear(self):
        if self.enabled:
            self.disp.clear()
            self.disp.display()
