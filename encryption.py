import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

class SteganographyEncoder:
    def __init__(self, root):
        self.root = root
        self.root.title("confidential medical image - Encoder")
        self.root.geometry("700x600")

        tk.Label(root, text="confidential medical image Encoder", font=("Helvetica", 20, "bold")).pack(pady=10)

        tk.Button(root, text="Select Source Image", command=self.load_image).pack(pady=5)
        tk.Button(root, text="Choose Output Filename", command=self.choose_output_filename).pack(pady=5)

        self.src_label = tk.Label(root, text="Source: None")
        self.src_label.pack()
        self.out_label = tk.Label(root, text="Output: None")
        self.out_label.pack()

        tk.Label(root, text="Message to hide:").pack(pady=5)
        self.text_box = tk.Text(root, height=6, width=70)
        self.text_box.pack(pady=5)

        tk.Button(root, text="Hide Message", command=self.hide_message).pack(pady=5)

        # Image preview area
        self.image_label = tk.Label(root, bg="lightgray")
        self.image_label.pack(pady=10)

        # Internal state
        self.original_image = None
        self.preview_tk = None
        self.output_path = None

    def load_image(self):
        path = filedialog.askopenfilename(filetypes=[("Images", "*.png;*.jpg;*.jpeg;*.bmp")])
        if not path:
            return
        self.original_image = Image.open(path).convert("RGB")
        self.src_label.config(text=f"Source: {path}")

        # Show preview
        preview = self.original_image.copy()
        preview.thumbnail((400, 300))
        self.preview_tk = ImageTk.PhotoImage(preview)
        self.image_label.config(image=self.preview_tk)

    def choose_output_filename(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png")]
        )
        if path:
            self.output_path = path
            self.out_label.config(text=f"Output: {path}")

    def hide_message(self):
        if self.original_image is None:
            messagebox.showerror("Error", "Select a source image first.")
            return
        if not self.output_path:
            messagebox.showerror("Error", "Choose an output filename first.")
            return

        message = self.text_box.get("1.0", "end-1c")
        if not message:
            messagebox.showerror("Error", "Enter a message to hide.")
            return

        try:
            self.encode_and_save(self.original_image, message, self.output_path)
            messagebox.showinfo("Success", f"Image saved as:\n{self.output_path}")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def encode_and_save(self, pil_image, message, out_path):
        """Simple LSB encoding (store message length + message)."""
        data = message.encode("utf-8")
        msg_len = len(data)

        width, height = pil_image.size
        max_bytes = width * height * 3 // 8  # each pixel gives 3 bits
        if msg_len > max_bytes:
            raise ValueError("Message too long for this image!")

        # Convert length to 32-bit binary
        length_bits = f"{msg_len:032b}"
        message_bits = ''.join(f"{byte:08b}" for byte in data)
        all_bits = length_bits + message_bits

        pixels = list(pil_image.getdata())
        new_pixels = []
        bit_index = 0

        for r, g, b in pixels:
            if bit_index < len(all_bits):
                r = (r & ~1) | int(all_bits[bit_index]); bit_index += 1
            if bit_index < len(all_bits):
                g = (g & ~1) | int(all_bits[bit_index]); bit_index += 1
            if bit_index < len(all_bits):
                b = (b & ~1) | int(all_bits[bit_index]); bit_index += 1
            new_pixels.append((r, g, b))

        encoded_img = Image.new("RGB", pil_image.size)
        encoded_img.putdata(new_pixels)
        encoded_img.save(out_path, "PNG")  # FORCE PNG save

if __name__ == "__main__":
    root = tk.Tk()
    app = SteganographyEncoder(root)
    root.mainloop()