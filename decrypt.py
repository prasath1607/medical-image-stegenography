import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

class SteganographyDecoder:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Steganography - Decoder")
        self.root.geometry("700x600")

        tk.Label(root, text="confidential medical image Decoder", font=("Helvetica", 20, "bold")).pack(pady=10)

        tk.Button(root, text="Select Encoded Image", command=self.load_image).pack(pady=5)
        tk.Button(root, text="Extract Message", command=self.extract_message).pack(pady=5)

        self.src_label = tk.Label(root, text="Encoded Image: None")
        self.src_label.pack()

        tk.Label(root, text="Extracted Message:").pack(pady=5)
        self.text_box = tk.Text(root, height=10, width=70, state="disabled")
        self.text_box.pack(pady=5)

        # Image preview area
        self.image_label = tk.Label(root, bg="lightgray")
        self.image_label.pack(pady=10)

        # Internal state
        self.encoded_image = None
        self.preview_tk = None
        self.src_path = None

    def load_image(self):
        path = filedialog.askopenfilename(filetypes=[("PNG Image", "*.png")])
        if not path:
            return
        self.encoded_image = Image.open(path).convert("RGB")
        self.src_path = path
        self.src_label.config(text=f"Encoded Image: {path}")

        # Show preview
        preview = self.encoded_image.copy()
        preview.thumbnail((400, 300))
        self.preview_tk = ImageTk.PhotoImage(preview)
        self.image_label.config(image=self.preview_tk)

    def extract_message(self):
        if self.encoded_image is None:
            messagebox.showerror("Error", "Select an encoded image first.")
            return

        try:
            hidden_message = self.decode_message(self.encoded_image)
            self.text_box.config(state="normal")
            self.text_box.delete("1.0", tk.END)
            self.text_box.insert(tk.END, hidden_message)
            self.text_box.config(state="disabled")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to extract message:\n{e}")

    def decode_message(self, pil_image):
        """Extract hidden message from image (reverse of encoder)."""
        pixels = list(pil_image.getdata())

        # Collect all bits
        bits = []
        for r, g, b in pixels:
            bits.append(str(r & 1))
            bits.append(str(g & 1))
            bits.append(str(b & 1))

        # First 32 bits = message length
        length_bits = "".join(bits[:32])
        msg_len = int(length_bits, 2)

        # Next msg_len * 8 bits = message
        message_bits = bits[32:32 + msg_len * 8]
        message_bytes = [int("".join(message_bits[i:i+8]), 2) for i in range(0, len(message_bits), 8)]
        message = bytes(message_bytes).decode("utf-8", errors="replace")
        return message

if __name__ == "__main__":
    root = tk.Tk()
    app = SteganographyDecoder(root)
    root.mainloop()