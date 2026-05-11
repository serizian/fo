import customtkinter as ctk
from tkinter import filedialog, messagebox
import pandas as pd
import os
import sys

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

class CSVConverterApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("CSV to XLSX/ODF Converter")
        self.geometry("500x350")
        self.resizable(False, False)

        self.input_file = ""
        self.output_file = ""

        self.create_widgets()

    def create_widgets(self):
        # Title
        self.title_label = ctk.CTkLabel(self, text="CSV Converter", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.pack(pady=20)

        # File Selection Frame
        self.file_frame = ctk.CTkFrame(self)
        self.file_frame.pack(pady=10, padx=20, fill="x")

        self.select_btn = ctk.CTkButton(self.file_frame, text="Select CSV File", command=self.select_csv)
        self.select_btn.pack(side="left", padx=10, pady=10)

        self.file_label = ctk.CTkLabel(self.file_frame, text="No file selected", text_color="gray")
        self.file_label.pack(side="left", padx=10, pady=10)

        # Options Frame
        self.options_frame = ctk.CTkFrame(self)
        self.options_frame.pack(pady=10, padx=20, fill="x")

        self.format_label = ctk.CTkLabel(self.options_frame, text="Output Format:")
        self.format_label.pack(side="left", padx=10, pady=10)

        self.format_var = ctk.StringVar(value=".xlsx")
        self.format_menu = ctk.CTkOptionMenu(self.options_frame, values=[".xlsx", ".ods"], variable=self.format_var)
        self.format_menu.pack(side="left", padx=10, pady=10)

        # Convert Button
        self.convert_btn = ctk.CTkButton(self, text="Convert and Save", command=self.convert_file, fg_color="green", hover_color="darkgreen")
        self.convert_btn.pack(pady=20)

    def select_csv(self):
        self.input_file = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if self.input_file:
            self.file_label.configure(text=os.path.basename(self.input_file), text_color="black")

    def convert_file(self):
        if not self.input_file:
            messagebox.showwarning("Warning", "Please select a CSV file first.")
            return

        output_format = self.format_var.get()
        default_ext = output_format

        self.output_file = filedialog.asksaveasfilename(
            defaultextension=default_ext,
            filetypes=[(f"{default_ext.upper()} Files", f"*{default_ext}")]
        )

        if not self.output_file:
            return

        try:
            self.process_conversion(self.input_file, self.output_file, output_format)
            messagebox.showinfo("Success", f"File successfully converted and saved as:\n{self.output_file}")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred during conversion:\n{e}")

    def process_conversion(self, input_csv, output_path, output_format):
        df = pd.read_csv(input_csv)
        if output_format == ".xlsx":
            df.to_excel(output_path, index=False)
        elif output_format == ".ods":
            df.to_excel(output_path, index=False, engine="odf")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        print("Running in test mode...")
    else:
        app = CSVConverterApp()
        app.mainloop()
