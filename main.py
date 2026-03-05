import customtkinter
from tkinter import filedialog

class App(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.textbox = customtkinter.CTkTextbox(self, width=400, corner_radius=0)
        self.textbox.grid(row=0, column=0, sticky="nsew")

        self.save_button = customtkinter.CTkButton(self, text="Save File", command=self.save_file)
        self.save_button.grid(row=1, column=0, pady=10)

    def save_file(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt"), ("All Files", "*.*")]
        )

        if file_path:
            content = self.textbox.get("1.0", "end")
            with open(file_path, "w") as file:
                file.write(content)

app = App()
app.mainloop()