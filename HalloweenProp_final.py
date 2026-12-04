import time
import board
import displayio
from fourwire import FourWire
from adafruit_gc9a01a import GC9A01A
import neopixel
from adafruit_display_shapes.circle import Circle
from adafruit_display_shapes.rect import Rect

#SPI & Display setup
displayio.release_displays()
spi = board.SPI()
tft_cs = board.D5
tft_dc = board.D6
tft_reset = board.D9

display_bus = FourWire(spi, command=tft_dc, chip_select=tft_cs, reset=tft_reset)
display = GC9A01A(display_bus, width=240, height=240)

#Neopixel ring set up
PIXEL_PIN = board.A0
NUM_PIXELS = 24
pixels = neopixel.NeoPixel(PIXEL_PIN, NUM_PIXELS, brightness=0.05, auto_write=False)

# --- GRAPHICS SETUP ---
main_group = displayio.Group()
display.root_group = main_group

CX, CY = 120, 120

COLOR_BG_CYAN = 0x00E1FF
COLOR_DARK_BLUE = 0x001122
COLOR_BLACK = 0x000000
COLOR_WHITE = 0xFFFFFF
CYAN = (0, 200, 255)
# 1. Background Fill (Bright Cyan)
bg = Rect(0, 0, 240, 240, fill=COLOR_BG_CYAN)
main_group.append(bg)

# 3. Four Basic Rectangles forming a cross/frame structure
# Rect(x, y, width, height)
BAR_WIDTH = 20
BAR_LENGTH = 200

# Top Bar
bar_top = Rect(CX - (BAR_WIDTH // 2), CY - BAR_LENGTH, BAR_WIDTH, BAR_LENGTH, fill=COLOR_BLACK)
main_group.append(bar_top)

# Bottom Bar
bar_bottom = Rect(CX - (BAR_WIDTH // 2), CY, BAR_WIDTH, BAR_LENGTH, fill=COLOR_BLACK)
main_group.append(bar_bottom)

# Left Bar
bar_left = Rect(CX - BAR_LENGTH, CY - (BAR_WIDTH // 2), BAR_LENGTH, BAR_WIDTH, fill=COLOR_BLACK)
main_group.append(bar_left)

# Right Bar
bar_right = Rect(CX, CY - (BAR_WIDTH // 2), BAR_LENGTH, BAR_WIDTH, fill=COLOR_BLACK)
main_group.append(bar_right)

# 4. Central Hub Overlays
hub_outer = Circle(CX, CY, 70, fill=COLOR_DARK_BLUE, outline=COLOR_BLACK)
main_group.append(hub_outer)

hub_inner = Circle(CX, CY, 50, fill=COLOR_BG_CYAN, outline=COLOR_WHITE)
main_group.append(hub_inner)

# --- MAIN LOOP ---
ARC_CYAN = (0, 200, 255)
while True:
    pixels.fill(CYAN)
    pixels.show()
    time.sleep(1)

