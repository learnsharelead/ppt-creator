"""Targeted analysis of Slide 1 and 2 for geometry"""
from pptx import Presentation
from pptx.util import Inches

def get_detailed_info(shape):
    res = f"{shape.name} ({shape.shape_type}) | Pos: ({round(shape.left.inches, 2)}, {round(shape.top.inches, 2)}) | Size: ({round(shape.width.inches, 2)}, {round(shape.height.inches, 2)})"
    if shape.has_text_frame:
        res += f" | Text: {shape.text[:50].strip()}"
        if shape.text_frame.paragraphs:
            p = shape.text_frame.paragraphs[0]
            if p.runs:
                r = p.runs[0]
                fs = f"{r.font.size.pt}pt" if r.font.size else "Auto"
                fn = r.font.name if r.font.name else "Default"
                res += f" | Font: {fn} {fs}"
                if r.font.color and r.font.color.rgb:
                    res += f" | Color: {r.font.color.rgb}"
    return res

ppt_path = r'gui\PGDM_Training_FULL_FILL.pptx'
prs = Presentation(ppt_path)

print(f"Total Slides: {len(prs.slides)}")

for i in range(2):
    print(f"\n--- SLIDE {i+1} ---")
    slide = prs.slides[i]
    for s in slide.shapes:
        print(get_detailed_info(s))
