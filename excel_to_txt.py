
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

class ExcelToTXTConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Conversor Excel a TXT")
        self.root.geometry("700x550")
        
        # Título
        title = tk.Label(root, text="Conversor de Excel a TXT", font=("Arial", 16, "bold"))
        title.pack(pady=15)
        
        # Instrucciones
        instructions = tk.Label(root, text="Copia los datos de Excel y pégalos aquí (Ctrl+V):", 
                               font=("Arial", 10))
        instructions.pack(pady=5)
        
        # Área de texto para pegar
        text_frame = tk.Frame(root)
        text_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        self.text_area = scrolledtext.ScrolledText(text_frame, 
                                                   font=("Courier New", 10),
                                                   wrap=tk.NONE,
                                                   height=20)
        self.text_area.pack(fill="both", expand=True)
        
        # Frame para botones
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)
        
        # Botón limpiar
        clear_btn = tk.Button(button_frame, text="🗑️ Limpiar", 
                             command=self.clear_text,
                             font=("Arial", 11),
                             bg="#f44336", fg="white",
                             padx=15, pady=8,
                             cursor="hand2")
        clear_btn.pack(side="left", padx=5)
        
        # Botón convertir
        convert_btn = tk.Button(button_frame, text="🔄 Convertir a TXT", 
                               command=self.convert_to_txt,
                               font=("Arial", 11),
                               bg="#4CAF50", fg="white",
                               padx=15, pady=8,
                               cursor="hand2")
        convert_btn.pack(side="left", padx=5)
    
    def clear_text(self):
        self.text_area.delete(1.0, tk.END)
    
    def convert_to_txt(self):
        # Obtener el texto del área
        content = self.text_area.get(1.0, tk.END).strip()
        
        if not content:
            messagebox.showwarning("Advertencia", "Por favor pega los datos de Excel primero")
            return
        
        try:
            # Procesar los datos (asumiendo que vienen separados por tabs de Excel)
            lines = content.split('\n')
            data = []
            
            for line in lines:
                if line.strip():
                    # Separar por tabulaciones (como viene de Excel)
                    row = line.split('\t')
                    data.append(row)
            
            if not data:
                messagebox.showerror("Error", "No se encontraron datos válidos")
                return
            
            # Calcular anchos para tabla alineada
            max_cols = max(len(row) for row in data)
            widths = []
            
            for i in range(max_cols):
                max_width = 0
                for row in data:
                    if i < len(row):
                        max_width = max(max_width, len(row[i]))
                widths.append(max_width)
            
            # Construir el contenido del TXT
            txt_content = ""
            for row in data:
                line = ""
                for i, col in enumerate(row):
                    line += col.ljust(widths[i] + 2)
                txt_content += line.rstrip() + "\n"
            
            # Solicitar dónde guardar el archivo
            save_path = filedialog.asksaveasfilename(
                title="Guardar archivo TXT",
                defaultextension=".txt",
                filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
            )
            
            if save_path:
                # Guardar el archivo TXT
                with open(save_path, 'w', encoding='utf-8') as file:
                    file.write(txt_content)
                
                messagebox.showinfo("Éxito", f"Archivo convertido exitosamente:\n{save_path}")
        
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error:\n{str(e)}")

# Crear la ventana principal
if __name__ == "__main__":
    root = tk.Tk()
    app = ExcelToTXTConverter(root)
    root.mainloop()