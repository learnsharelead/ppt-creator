import sys
from pptx import Presentation
from pptx.util import Inches

sys.stdout.reconfigure(encoding='utf-8')

ref_path = r'gui\PGDM_Training_FULL_FILL.pptx'
gen_path = r'gui\PGDM_Placement_Training_Plan_ABS_enhanced.pptx'

def analyze_slide(prs, slide_idx, label):
    if slide_idx >= len(prs.slides):
        print(f"{label}: Slide {slide_idx+1} NOT FOUND")
        return
        
    print(f"\n--- {label} SLIDE {slide_idx+1} ---")
    slide = prs.slides[slide_idx]
    
    # Check background if accessible, often is not direct
    
    for i, shape in enumerate(slide.shapes):
        try:
            l, t = round(shape.left.inches, 2), round(shape.top.inches, 2)
            w, h = round(shape.width.inches, 2), round(shape.height.inches, 2)
            fill = "None"
            try:
                if shape.fill.type == 1: fill = f"RGB({shape.fill.fore_color.rgb})"
            except: pass
            
            text = ""
            font_details = ""
            if shape.has_text_frame:
                text = shape.text[:50].strip().replace('\n', ' ')
                if shape.text_frame.paragraphs:
                    for p in shape.text_frame.paragraphs:
                        if p.runs:
                            r = p.runs[0]
                            fs = r.font.size.pt if r.font.size else "Auto"
                            fn = r.font.name
                            fc = str(r.font.color.rgb) if r.font.color and hasattr(r.font.color, 'rgb') else "?"
                            font_details = f"Font: {fn}, Size: {fs}, Color: {fc}"
                            break
            
            if shape.shape_type == 13: # Picture
                 print(f"[{i}] Picture | Pos: ({l}, {t}) | Size: ({w}, {h})")
            else:
                 print(f"[{i}] {shape.shape_type} | Pos: ({l}, {t}) | Size: ({w}, {h}) | Fill: {fill} | Text: {text} | {font_details}")
        except Exception as e:
            print(f"Error on shape {i}: {e}")



if __name__ == "__main__":
    with open("comparison_result_utf8.txt", "w", encoding="utf-8") as f:
        sys.stdout = f
        print("Loading Reference...")
        try:
            ref_prs = Presentation(ref_path)
            print("Loading Generated...")
            gen_prs = Presentation(gen_path)
            
            # Compare Slide 1 (Title)
            analyze_slide(ref_prs, 0, "REF")
            analyze_slide(gen_prs, 0, "GEN")
            
            # Compare Slide 2 (Content)
            analyze_slide(ref_prs, 1, "REF")
            analyze_slide(gen_prs, 1, "GEN")
        except Exception as e:
             print(f"Error: {e}")
