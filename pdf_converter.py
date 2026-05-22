# imports ------------------------------------------------------
from pathlib import Path
from pypdf import PdfReader
from gtts import gTTS
from tkinter import filedialog, messagebox


# ------------------------------------------------------ pdf converter class ------------------------------------------------------
class PDFConverter:
    def __init__(self):
        self.pdf_file = None
        self.pdf_content = ""
        self.default_lang = 'en'
        self.default_wave_name = 'text-to-speech.wav'
        self.wave_path = None

    def get_pdf(self):
        if self.pdf_file is not None and self.pdf_content != "":
            self.__init__()

        # get the image path ------------------------------------------------------
        file_path = filedialog.askopenfilename()

        # read and save the file ------------------------------------------------------
        self.pdf_file = PdfReader(file_path)
        for page in self.pdf_file.pages:
            self.pdf_content = page.extract_text() + '\n'

        messagebox.showinfo("Imported", "Your file has been imported successfully.")

    def convert_pdf(self, language, wave_name):
        if self.pdf_file is not None and self.pdf_content != "": # make sure a pdf has been imported first
            # convert PDF into an audio file ------------------------------------------------------
            if language == "":
                language = self.default_lang
            tts = gTTS(self.pdf_content, lang=language, tld='com')

            # export that audio file ------------------------------------------------------
            # handle the file extension
            if wave_name[-4:] != '.wav':
                wave_name = wave_name + '.wav'

            # flexibility to allow the use to leave file name and file path blank
            if wave_name != ".wav" and self.wave_path is not None: # wave name and wave path
                wave_path = self.wave_path + f'/{wave_name}'
            elif wave_name != ".wav" and self.wave_path is None: # wave name but no wave path
                wave_path = Path.home() / 'Downloads' / wave_name
            elif wave_name == ".wav" and self.wave_path is not None: # no wave name but a wave path
                wave_path = self.wave_path + f'/{self.default_wave_name}'
            else: #no wave name and no wave path
                wave_path = Path.home() / 'Downloads' / self.default_wave_name

            with open(wave_path, 'wb') as wave_file:
                tts.write_to_fp(wave_file)

            messagebox.showinfo("Exported", "Your file has been converted and exported successfully.")
        else:
            messagebox.showinfo("ERROR", "Import a file before you attempt to export one!")

    def get_wave_path(self):
        self.wave_path = filedialog.askdirectory()