
import sys
print(sys.executable)

import qrcode
print("تم تحميل qrcode بنجاح")


# البيانات التي تريد وضعها في الباركود
data = """
الاسم:أحمد محمد
الرقم: 01012345678
العنوان: المحلة الكبرى - الغربية - مصر
"""

# إنشاء QR Code
qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=5
)

qr.add_data(data)
qr.make(fit=True)

# إنشاء الصورة
img = qr.make_image(fill_color="black", back_color="white")

# حفظ الصورة
img.save("my_qrcode.png")

print("تم إنشاء الباركود بنجاح")