import sys
from pptx import Presentation
from pptx.util import Inches

sys.stdout.reconfigure(encoding='utf-8')

# Check both reference and the "worst" output
paths = [
    r'gui\PGDM_Training_FULL_FILL.pptx',
    r'gui\PGDM_Placement_Training_Plan_ABS_enhanced.pptx'
]

for p in paths:
    print(f"\n--- ANALYZING: {p} ---")
    try:
        prs = Presentation(p)
        slide = prs.slides[0] # Title slide
        
        print(f"Slide 1 Shape Count: {len(slide.shapes)}")
        for i, shape in enumerate(slide.shapes):
            l = round(shape.left.inches, 2)
            t = round(shape.top.inches, 2)
            w = round(shape.width.inches, 2)
            h = round(shape.height.inches, 2)
            name = shape.name
            type_name = str(shape.shape_type)
            
            # Check fill
            fill_info = "No Fill"
            try:
                if shape.fill.type == 1: # Solid
                    fill_info = f"Solid {shape.fill.fore_color.rgb}"
            except: pass
            
            # Check text
            text_preview = ""
            if shape.has_text_frame:
                text_preview = shape.text[:30].replace('\n', ' ')
            
            print(f"[{i}] {name} ({type_name}) | Pos: {l},{t} | Size: {w}x{h} | Fill: {fill_info} | Text: {text_preview}")
            
    except Exception as e:
        print(f"Error reading {p}: {e}")
