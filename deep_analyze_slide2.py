import sys
from pptx import Presentation
from pptx.util import Inches

sys.stdout.reconfigure(encoding='utf-8')

ppt_path = r'gui\PGDM_Training_FULL_FILL.pptx'
prs = Presentation(ppt_path)

print("DETAILED SLIDE 2 ANALYSIS")
slide = prs.slides[1] # Slide 2
for shape in slide.shapes:
    l, t = round(shape.left.inches, 2), round(shape.top.inches, 2)
    w, h = round(shape.width.inches, 2), round(shape.height.inches, 2)
    text = ""
    font_info = ""
    if shape.has_text_frame:
        text = shape.text[:40].strip()
        if shape.text_frame.paragraphs and shape.text_frame.paragraphs[0].runs:
            r = shape.text_frame.paragraphs[0].runs[0]
            font_info = f"Font: {r.font.name} {r.font.size.pt if r.font.size else 'Auto'}pt Color: {r.font.color.rgb if r.font.color and r.font.color.rgb else 'None'}"
    
    fill = "None"
    try:
        if shape.fill.type == 1: fill = str(shape.fill.fore_color.rgb)
    except: pass
    
    print(f"[{shape.name}] Type: {shape.shape_type} | Pos: ({l}, {t}) | Size: ({w}, {h}) | Fill: {fill} | Text: {text} | {font_info}")
