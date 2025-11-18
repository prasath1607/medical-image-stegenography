# medical-image-stegenography
🏥🔐 Medical Image Steganography Using LSB Technique

This project implements a Medical Image Steganography Tool that securely hides and extracts confidential text inside medical images using the Least Significant Bit (LSB) technique.
It includes two GUI applications:

Encoder → Hide sensitive patient/medical information inside an image

Decoder → Extract hidden information from the encoded image

Both applications are built using Python, Tkinter, and PIL (Pillow).

📌 Why This Project?

Medical data such as patient reports, prescriptions, diagnosis results, and scan images are highly sensitive.
Steganography allows embedding confidential text inside images without visibly altering them.

This project helps to:

Protect patient information

Secure medical communication between hospital systems

Prevent unauthorized access

Add an extra layer of security besides encryption

🔍 How It Works

The project uses the LSB (Least Significant Bit) technique to hide message bits inside pixel values.

🔹 Encoding (Hiding Data)

User selects a medical image (PNG/JPG/BMP).

User enters the message (e.g., patient ID, medical diagnosis, etc.)

Message is converted into binary bits.

Each bit is stored inside the least significant bit of pixel RGB values.

Output saved as a new encoded PNG image.

🔹 Decoding (Extracting Data)

User selects the encoded image.

Application reads the LSBs of all pixels.

First 32 bits → represent message length

Remaining bits → actual hidden message

Extracted text displayed to the user.

🧠 Technology Stack
Component	Technology
Language	Python
GUI Framework	Tkinter
Image Library	Pillow (PIL)
Technique	LSB Steganography
Input	Medical image (.png/.jpg/.jpeg/.bmp)
Output	Encoded medical image (.png)
