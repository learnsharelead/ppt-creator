"""Safer analysis of reference PPT"""
from pptx import Presentation
from pptx.util import Inches

def safe_get_color(shape):
    try:
        if shape.fill.type == 1:
            return str(shape.fill.fore_color.rgb)
    except:
        pass
    return "N/A"

try:
    ppt_path = r'gui\PGDM_Training_FULL_FILL.pptx'
    prs = Presentation(ppt_path)
    
    print(f"Presentation loaded. Slide count: {len(prs.slides)}")
    
    # Try direct indexing instead of iteration
    for i in range(min(5, len(prs.slides))):
        try:
            print(f"\n--- Slide {i+1} ---")
            slide = prs.slides[i]
            
            # Check for background
            try:
                if slide.background.fill.type == 1:
                    print(f"BG Color: {slide.background.fill.fore_color.rgb}")
            except:
                pass
                
            for s_idx, shape in enumerate(slide.shapes):
                try:
                    name = shape.name
                    stype = shape.shape_type
                    l, t = round(shape.left.inches, 2), round(shape.top.inches, 2)
                    w, h = round(shape.width.inches, 2), round(shape.height.inches, 2)
                    
                    text = ""
                    font_size = "N/A"
                    if shape.has_text_frame:
                        text = shape.text_frame.text[:40].replace('\n', ' ')
                        if shape.text_frame.paragraphs and shape.text_frame.paragraphs[0].runs:
                            run = shape.text_frame.paragraphs[0].runs[0]
                            if run.font.size: font_size = run.font.size.pt
                    
                    print(f"Shp {s_idx}: {name} | Type {stype} | Pos ({l}, {t}) | Size ({w}, {h}) | Text: {text} | FS: {font_size}")
                except Exception as e:
                    print(f"Error analyzing shape {s_idx}: {e}")
                    
        except Exception as e:
            print(f"Error analyzing slide {i+1}: {e}")
            
except Exception as e:
    print(f"Global Error: {e}")
