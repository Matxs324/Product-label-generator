Product Label Generator
Author: Matxs324
Description: Converts a text inventory into a printable PDF grid of labels.
"""
from fpdf import FPDF
import os

class LabelGenerator:
    def __init__(self):
        """Initialize PDF settings and label dimensions."""
        self.pdf = FPDF(unit='mm', format='A4')
        self.pdf.set_auto_page_break(auto=False)
        self.pdf.add_page()
        
        # Label Configuration (50x30mm)
        self.ancho_et = 50 
        self.alto_et = 30  
        self.margen_entre_x = 1 
        self.margen_entre_y = 3 
        self.x_inicio = 4       
        self.y_inicio = 10      
        self.logo = "logo.jpeg" 

    def create_label(self, x, y, name, price):
        """Draws a single label at the specified coordinates."""
        self.pdf.set_draw_color(0, 0, 0)
        self.pdf.rect(x, y, self.ancho_et, self.alto_et)
        
        # Logo handling
        if os.path.exists(self.logo):
            self.pdf.image(self.logo, x + 17.5, y + 2, 15) 
        
        # Product Name handling
        self.pdf.set_font("helvetica", 'B', 8)
        self.pdf.set_text_color(0, 0, 0)
        self.pdf.set_xy(x + 2, y + 13) 
        
        # Clean encoding for PDF compatibility
        clean_name = name.upper().replace('’', "'").replace('—', '-')
        final_name = clean_name.encode('latin-1', 'ignore').decode('latin-1')
        self.pdf.multi_cell(self.ancho_et - 4, 3.2, txt=final_name, align='C')
        
        # Price handling
        self.pdf.set_font("helvetica", 'B', 16)
        self.pdf.set_text_color(200, 0, 0)
        self.pdf.set_xy(x, y + 20) 
        self.pdf.cell(self.ancho_et, 8, txt=f"$ {price}", ln=0, align='C')

    def run(self):
        """Main loop to process the inventory file."""
        x_actual, y_actual = self.x_inicio, self.y_inicio
        col = 0

        try:
            with open("inventory.txt", "r", encoding="utf-8") as file:
                for line in file:
                    line = line.strip()
                    if not line or "," not in line: continue
                    
                    name, price = line.split(",")[0].strip(), line.split(",")[1].strip()
                    self.create_label(x_actual, y_actual, name, price)
                    
                    col += 1
                    if col % 4 == 0:
                        x_actual = self.x_inicio
                        y_actual += self.alto_et + self.margen_entre_y
                    else:
                        x_actual += self.ancho_et + self.margen_entre_x

                    # New page check
                    if y_actual + self.alto_et > 285:
                        self.pdf.add_page()
                        x_actual, y_actual = self.x_inicio, self.y_inicio
                        col = 0

            self.pdf.output("Product_Labels.pdf")
            print("Successfully generated: Product_Labels.pdf")
            
        except Exception as e:
            print(f"Error processing inventory: {e}")

if __name__ == "__main__":
    LabelGenerator().run()
