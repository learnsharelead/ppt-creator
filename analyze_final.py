import sys
from pptx import Presentation
from pptx.util import Inches

def analyze():
    try:
        ppt_path = r'gui\PGDM_Training_FULL_FILL.pptx'
        prs = Presentation(ppt_path)
        
        with open('ref_analysis_final.txt', 'w', encoding='utf-8') as f:
            f.write(f"Total Slides: {len(prs.slides)}\n")
            
            for i in range(min(5, len(prs.slides))):
                f.write(f"\n--- SLIDE {i+1} ---\n")
                slide = prs.slides[i]
                
                # Slide dimensions
                f.write(f"Slide Size: {round(prs.slide_width.inches, 2)} x {round(prs.slide_height.inches, 2)}\n")
                
                for shape in slide.shapes:
                    l, t = round(shape.left.inches, 2), round(shape.top.inches, 2)
                    w, h = round(shape.width.inches, 2), round(shape.height.inches, 2)
                    
                    fill = "None"
                    try:
                        if shape.fill.type == 1:
                            fill = f"RGB({shape.fill.fore_color.rgb})"
                    except: pass
                    
                    text_info = ""
                    if shape.has_text_frame:
                        text = shape.text[:100].strip().replace('\n', ' ')
                        font_name = "None"
                        font_size = "N/A"
                        font_color = "N/A"
                        if shape.text_frame.paragraphs and shape.text_frame.paragraphs[0].runs:
                            r = shape.text_frame.paragraphs[0].runs[0]
                            font_name = r.font.name
                            font_size = r.font.size.pt if r.font.size else "Auto"
                            if r.font.color and r.font.color.rgb:
                                font_color = str(r.font.color.rgb)
                        text_info = f" | Text: {text} | Font: {font_name} | Size: {font_size} | Color: {font_color}"
                        
                    f.write(f"[{shape.name}] Type: {shape.shape_type} | Pos: ({l}, {t}) | Size: ({w}, {h}) | Fill: {fill}{text_info}\n")
                    
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    analyze()
