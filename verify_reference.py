import sys
from pptx import Presentation
from pptx.util import Inches

sys.stdout.reconfigure(encoding='utf-8')

ppt_path = r'gui\PGDM_Training_FULL_FILL.pptx'
prs = Presentation(ppt_path)

print(f"Total Slides: {len(prs.slides)}")

# Analyze ALL shapes on Slide 2 and 3 to see the pattern
for i in [1, 2]:
    print(f"\n--- SLIDE {i+1} ---")
    slide = prs.slides[i]
    for shape in slide.shapes:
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
                if shape.text_frame.paragraphs and shape.text_frame.paragraphs[0].runs:
                    r = shape.text_frame.paragraphs[0].runs[0]
                    fs = r.font.size.pt if r.font.size else "Auto"
                    fn = r.font.name
                    font_details = f"Font: {fn}, Size: {fs}, Color: {r.font.color.rgb if r.font.color and r.font.color.rgb else '?'}"

            print(f"[{shape.name}] {shape.shape_type} | Pos: ({l}, {t}) | Size: ({w}, {h}) | Fill: {fill} | Text: {text} | {font_details}")
        except Exception as e:
            print(f"Error on shape: {e}")
