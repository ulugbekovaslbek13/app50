import pytesseract
from PIL import Image, ImageEnhance, ImageFilter
import os

# Tesseract manzili (Windows uchun)
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def process_image(image_path):
    # 1. Rasmni ochish va sifatini yaxshilash
    img = Image.open(image_path)
    img = img.convert('L') # Qora-oq rangga o'tkazish (o'qish oson bo'lishi uchun)
    img = img.filter(ImageFilter.SHARPEN) # Ravshanlashtirish
    
    # 2. Matnni aniqlash (Ingliz va Rus/O'zbek tillari uchun)
    print("AI rasm ichidagi ma'lumotlarni o'qimoqda...")
    text = pytesseract.image_to_string(img, lang='eng+rus')
    
    return text

def save_to_file(content, filename="scanned_data.txt"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"\n✅ Muvaffaqiyatli bajarildi! Ma'lumotlar '{filename}' fayliga saqlandi.")

def main():
    print("--- 🚀 AI DATA EXTRACTOR v2.0 ---")
    img_path = input("Rasm manzilini kiriting (masalan: document.png): ").strip()
    
    if os.path.exists(img_path):
        try:
            result = process_image(img_path)
            print("\n--- ANIQLANGAN MATN ---")
            print(result)
            print("-----------------------")
            
            save_choice = input("Ma'lumotni saqlaymizmi? (y/n): ")
            if save_choice.lower() == 'y':
                save_to_file(result)
        except Exception as e:
            print(f"Xato yuz berdi: {e}")
    else:
        print("Fayl topilmadi! Iltimos, manzilni to'g'ri kiriting.")
    
    input("\nYopish uchun Enter bosing...")

if __name__ == "__main__":
    main()