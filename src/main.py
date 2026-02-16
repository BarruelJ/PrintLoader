import os
import sys
from tkinter import *
import customtkinter
from PIL import Image
from CTkMessagebox import CTkMessagebox

# ReportLab imports
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, Table, TableStyle

def resource_path(relative_path):
    """ Gestion des chemins pour l'EXE unique """
    try:
        base_path = sys._MEIPASS # Dossier temporaire de l'EXE
    except Exception:
        base_path = os.path.abspath(".") # Dossier de développement
    return os.path.join(base_path, relative_path)

# Chargement de la police via resource_path
pdfmetrics.registerFont(TTFont('Cocon-Light', resource_path('assets/Cocon-Light.ttf')))

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("blue")

def generate_pdf(entries, logo_var, size_type):
    desktop = os.path.expanduser("~/Desktop")
    c = canvas.Canvas(f"{desktop}/etiquette-fromage.pdf", pagesize=(90*mm, 75*mm))
    
    c.setFillColor(colors.black)
    c.rect(0, 0, 90*mm, 70*mm, fill=True)
    c.setFillColor(colors.white)
    
    if logo_var.get() != "Aucun":
        # Utilisation de resource_path pour le logo 
        img_path = resource_path(f"assets/{logo_var.get()}.png")
        img = Image.open(img_path)
        c.drawImage(ImageReader(img), 68*mm, 3*mm, width=20*mm, height=20*mm)
    
    # logique PDF
    c.setFont("Cocon-Light", 22)
    c.saveState()
    c.translate(45*mm, 67*mm)
    c.rotate(180)
    c.drawCentredString(0, 0, entries[0].get().upper())
    c.restoreState()

    styles = getSampleStyleSheet()
    styleN = styles['Normal']
    styleN.fontName, styleN.fontSize, styleN.textColor = 'Cocon-Light', 24, colors.white
    styleN.alignment, styleN.leading = 1, 24
    
    para = Paragraph(entries[1].get().upper(), styleN)
    table = Table([[para]], colWidths=[90*mm], rowHeights=[30*mm])
    table.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP')]))
    table.wrapOn(c, 90*mm, 30*mm)
    table.drawOn(c, 0, 28*mm)

    c.setLineWidth(0.1*mm)
    c.setStrokeColor(colors.white)
    c.line(0, 58*mm, 90*mm, 58*mm)

    c.setFont("Cocon-Light", 9)
    c.drawString(2*mm, 7*mm, entries[2].get().upper())
    c.drawString(2*mm, 2*mm, entries[3].get().upper())
    c.drawRightString(88*mm, 2*mm, entries[4].get().upper())
    c.save()

def open_form(title_text, size_label):
    form_win = customtkinter.CTkToplevel()
    form_win.title('Print loader')
    form_win.geometry('1000x850')
    # Icône via resource_path
    form_win.iconbitmap(resource_path('assets/iconApp.ico'))
    form_win.grab_set()

    customtkinter.CTkLabel(form_win, text="Impression Étiquette", font=("Cocon-light", 30)).pack(pady=20)

    entries = []
    descriptions = ["Code", "Désignation", "Marque", "Origine", "Type"]
    for desc in descriptions:
        e = customtkinter.CTkEntry(form_win, width=600, height=50, placeholder_text=desc,
                                   justify='center', font=("Cocon-light", 20), corner_radius=20,
                                   border_color="#1f6aa5", border_width=1)
        e.pack(pady=15)
        entries.append(e)

    logo_var = customtkinter.StringVar(value="Aucun")
    my_combo = customtkinter.CTkComboBox(form_win, variable=logo_var, values=["Aucun", "Brebis", "Chèvre", "Vache"],
                                         width=300, height=50, font=("Cocon-light", 20), justify='center',
                                         dropdown_font=("Cocon-light", 15), corner_radius=10,
                                         button_hover_color="#1f6aa5", border_color="#1f6aa5",
                                         dropdown_hover_color="#1f6aa5", border_width=1)
    my_combo.pack(pady=10)

    def handle_generate():
        generate_pdf(entries, logo_var, size_label)
        msg = CTkMessagebox(title="Info", message="Étiquette générée", icon="check",
                            option_1="Quitter", option_2="Continuer", font=("Cocon-light", 18),
                            button_color="#343638", button_hover_color="#1f6aa5")
        if msg.get() == "Quitter":
            form_win.destroy()
        else:
            for e in entries: e.delete(0, 'end')
            my_combo.set("Aucun")

    customtkinter.CTkButton(form_win, text="Générer le PDF", command=handle_generate,
                            width=300, height=80, font=("Cocon-light", 24),
                            fg_color="#343638", hover_color="#1f6aa5", corner_radius=20).pack(pady=20)

# Menu Principal 
root = customtkinter.CTk()
root.title('Print loader')
root.geometry('1000x800')
# Icône via resource_path
root.iconbitmap(resource_path('assets/iconApp.ico'))

customtkinter.CTkLabel(root, text="Choisir le type d'impression", font=("Cocon-light", 30)).pack(pady=40)

btn_style = {"width": 300, "height": 80, "font": ("Cocon-light", 24),
             "fg_color": "#343638", "hover_color": "#1f6aa5", "corner_radius": 20}

customtkinter.CTkButton(root, text="Affiche A4", command=lambda: open_form("Affiche A4", "A4"), **btn_style).pack(pady=15)
customtkinter.CTkButton(root, text="Service-Arrière", command=lambda: open_form("Service-Arrière", "Arriere"), **btn_style).pack(pady=15)

root.mainloop()