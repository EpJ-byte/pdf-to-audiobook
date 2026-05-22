# ------------------------------------------------------ setup ------------------------------------------------------
# imports ------------------------------------------------------
from tkinter import *
from tkinter import ttk
import gtts
from pdf_converter import PDFConverter

pdf_converter = PDFConverter()

# tkinter ------------------------------------------------------
root = Tk()
root.title("PDFConverter")
frm = ttk.Frame(root, padding='10')
frm.grid()


# ------------------------------------------------------ interface ------------------------------------------------------
# title ------------------------------------------------------
title_label = ttk.Label(frm, text='PDF Converter', font=('Arial', 30))
title_label.grid(column=0, row=0, columnspan=2)

subtitle_label = ttk.Label(frm, text='Convert your PDFs to audio files.')
subtitle_label.grid(column=0, row=1, columnspan=2, pady=(0, 20))

# user inputs ------------------------------------------------------
lang_menu = ttk.Menubutton(frm, text="language")

langs = gtts.lang.tts_langs()
menu = Menu(lang_menu)
option_var = StringVar()
for option in langs:
    menu.add_radiobutton(label=langs[option], value=option, variable=option_var)
lang_menu['menu'] = menu

lang_menu.grid(column=0, row=3)

name_label = ttk.Label(frm, text='Name')
name_label.grid(column=0, row=4)
name_entry = ttk.Entry(frm)
name_entry.grid(column=1, row=4)

file_path_button = ttk.Button(frm, text='Add custom file path', command=pdf_converter.get_wave_path)
file_path_button.grid(column=1, row=3)

# port buttons ------------------------------------------------------
import_button = ttk.Button(frm, text='Import', command=pdf_converter.get_pdf)
import_button.grid(column=0, row=2)

export_button = ttk.Button(frm, text='Export', command=lambda: pdf_converter.convert_pdf(language=option_var.get(), wave_name=name_entry.get()))
export_button.grid(column=1, row=2)


root.mainloop()
