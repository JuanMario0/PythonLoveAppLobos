import os
import random
from tkinter import Tk, Canvas, NW
from PIL import Image, ImageTk


def find_images():
    exts = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".bmp"}
    files = [f for f in os.listdir(os.getcwd()) if os.path.splitext(f)[1].lower() in exts]
    files.sort()
    if len(files) < 2:
        raise RuntimeError("Se requieren al menos dos imágenes en la carpeta.")
    return files[:2]


def fit_image(img, width, height):
    if width <= 0 or height <= 0:
        return img
    iw, ih = img.size
    scale = min(width / iw, height / ih)
    nw, nh = max(1, int(iw * scale)), max(1, int(ih * scale))
    resized = img.resize((nw, nh), Image.LANCZOS)
    cw, ch = max(1, int(width)), max(1, int(height))
    canvas = Image.new("RGB", (cw, ch), (0, 0, 0))
    x = (cw - nw) // 2
    y = (ch - nh) // 2
    canvas.paste(resized, (x, y))
    return canvas


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Día del Amor y la Amistad")
        self.w, self.h = 960, 640
        self.canvas = Canvas(self.root, width=self.w, height=self.h, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        paths = find_images()
        self.src_images = [Image.open(p).convert("RGB") for p in paths]
        self.base_images = [self.src_images[0], self.src_images[1]]
        self.tk_image = None
        self.canvas_img = self.canvas.create_image(0, 0, anchor=NW, image=None)
        self.alpha = 0.0
        self.fade_dir = 1
        self.fade_speed = 0.02
        self.fade_delay = 40
        self.hearts = []
        self.heart_count = 30
        self.title_items = []
        self.subtitle_items = []
        self.root.bind("<Configure>", self.on_resize)
        self.create_texts()
        self.init_hearts()
        self.update_background()
        self.animate()
        self.animate_hearts()

    def on_resize(self, event):
        if event.width == self.w and event.height == self.h:
            return
        self.w, self.h = event.width, event.height
        self.update_background()
        self.position_texts()

    def update_background(self):
        a = fit_image(self.src_images[0], self.w, self.h)
        b = fit_image(self.src_images[1], self.w, self.h)
        self.base_images = [a, b]
        blended = Image.blend(a, b, max(0.0, min(1.0, self.alpha)))
        self.tk_image = ImageTk.PhotoImage(blended)
        self.canvas.itemconfigure(self.canvas_img, image=self.tk_image)
        self.canvas.coords(self.canvas_img, 0, 0)

    def animate(self):
        self.alpha += self.fade_dir * self.fade_speed
        if self.alpha >= 1.0:
            self.alpha = 1.0
            self.fade_dir = -1
        elif self.alpha <= 0.0:
            self.alpha = 0.0
            self.fade_dir = 1
        blended = Image.blend(self.base_images[0], self.base_images[1], self.alpha)
        self.tk_image = ImageTk.PhotoImage(blended)
        self.canvas.itemconfigure(self.canvas_img, image=self.tk_image)
        self.root.after(self.fade_delay, self.animate)

    def init_hearts(self):
        for _ in range(self.heart_count):
            x = random.randint(0, self.w)
            y = random.randint(0, self.h)
            size = random.randint(12, 28)
            vy = -random.uniform(0.6, 1.8)
            vx = random.uniform(-0.4, 0.4)
            color = random.choice(["#ff4d6d", "#ff6b6b", "#ff2d55", "#ff8fa3", "#e63946", "#ff4d88"])
            item = self.canvas.create_text(x, y, text="❤", fill=color, font=("Arial", size, "bold"))
            self.hearts.append([item, vx, vy, size])

    def animate_hearts(self):
        for heart in self.hearts:
            item, vx, vy, size = heart
            self.canvas.move(item, vx, vy)
            x, y = self.canvas.coords(item)
            if y < -30:
                nx = random.randint(0, self.w)
                ny = self.h + random.randint(10, 120)
                self.canvas.coords(item, nx, ny)
        self.root.after(30, self.animate_hearts)

    def create_texts(self):
        title = "Feliz Día del Amor y la Amistad"
        subtitle = "Para celebrar con cariño"
        for dx, dy, color in [(-2, -2, "#000000"), (2, 2, "#000000"), (0, 0, "#ffffff")]:
            it = self.canvas.create_text(self.w // 2 + dx, int(self.h * 0.1) + dy, text=title, fill=color, font=("Arial", 36, "bold"))
            self.title_items.append(it)
        for dx, dy, color in [(-1, -1, "#000000"), (1, 1, "#000000"), (0, 0, "#ffe5ec")]:
            it = self.canvas.create_text(self.w // 2 + dx, int(self.h * 0.18) + dy, text=subtitle, fill=color, font=("Arial", 20))
            self.subtitle_items.append(it)

    def position_texts(self):
        ty = int(self.h * 0.1)
        sy = int(self.h * 0.18)
        shifts = [(-2, -2), (2, 2), (0, 0)]
        for i, it in enumerate(self.title_items):
            dx, dy = shifts[i % 3]
            self.canvas.coords(it, self.w // 2 + dx, ty + dy)
        for i, it in enumerate(self.subtitle_items):
            dx, dy = shifts[i % 3]
            self.canvas.coords(it, self.w // 2 + dx, sy + dy)


if __name__ == "__main__":
    root = Tk()
    app = App(root)
    root.minsize(640, 420)
    root.mainloop()

