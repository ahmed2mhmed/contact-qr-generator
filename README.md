# Contact QR Generator

A lightweight Python tool that encodes contact information (name, phone number, and address) into a scannable QR code and exports it as a PNG image, with full Arabic text support.

## Features

- Generates a QR code from contact details
- Supports Arabic text (UTF-8)
- Uses the vCard format, so the phone can save it directly as a contact
- Exports the result as a PNG image

## Requirements

- Python 3.8+
- `qrcode` library with Pillow

## Installation

```bash
pip install qrcode[pil]
```

## Usage

1. Edit the contact details inside `project_qr.py`.
2. Run the script:

```bash
python project_qr.py
```

3. The QR code will be saved as `my_qrcode.png` in the same folder.

## Example

Scan the generated QR code with your phone camera to add the contact instantly.

## License

MIT
