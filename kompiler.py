import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from PIL import Image
import fitz  # PyMuPDF
import os

def images_to_pdf():
    file_paths = filedialog.askopenfilenames(
        title="Wybierz zdjęcia",
        filetypes=[("Pliki obrazów", "*.jpg *.jpeg *.png *.bmp *.tiff *.webp")]
    )
    if not file_paths:
        return

    save_path = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        filetypes=[("Plik PDF", "*.pdf")],
        title="Zapisz jako PDF"
    )
    if not save_path:
        return

    images = []
    for path in file_paths:
        img = Image.open(path)
        if img.mode != 'RGB':
            img = img.convert('RGB')
        images.append(img)

    if images:
        images[0].save(save_path, save_all=True, append_images=images[1:])
        messagebox.showinfo("Sukces", f"Zapisano PDF:\n{save_path}")

def pdf_to_images():
    pdf_path = filedialog.askopenfilename(
        title="Wybierz plik PDF",
        filetypes=[("Pliki PDF", "*.pdf")]
    )
    if not pdf_path:
        return

    output_dir = filedialog.askdirectory(title="Wybierz folder do zapisu obrazów")
    if not output_dir:
        return

    fmt = simpledialog.askstring("Format", "Podaj format zapisu (jpg/png):", initialvalue="jpg")
    if fmt not in ["jpg", "png"]:
        messagebox.showerror("Błąd", "Nieprawidłowy format. Wpisz 'jpg' lub 'png'.")
        return

    doc = fitz.open(pdf_path)
    for i, page in enumerate(doc):
        pix = page.get_pixmap(dpi=300)
        output_path = os.path.join(output_dir, f"page_{i+1}.{fmt}")
        pix.save(output_path)

    messagebox.showinfo("Sukces", f"Zapisano {len(doc)} stron jako obrazy w folderze:\n{output_dir}")

def main():
    root = tk.Tk()
    root.title("Konwerter zdjęć <-> PDF")
    root.geometry("300x200")

    tk.Label(root, text="Wybierz operację:", font=("Arial", 12)).pack(pady=10)

    tk.Button(root, text="Zdjęcia → PDF", command=images_to_pdf, width=20, height=2).pack(pady=5)
    tk.Button(root, text="PDF → Zdjęcia", command=pdf_to_images, width=20, height=2).pack(pady=5)
    tk.Button(root, text="Zamknij", command=root.quit, width=20, height=2).pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()
