"""Deep analysis of reference PPT layouts and geometry"""
from pptx import Presentation
from pptx.util import Inches

ppt_path = r'gui\PGDM_Training_FULL_FILL.pptx'
prs = Presentation(ppt_path)

def analyze_shape(shape):
    res = {
        "name": shape.name,
        "type": str(shape.shape_type),
        "left": round(shape.left.inches, 2),
        "top": round(shape.top.inches, 2),
        "width": round(shape.width.inches, 2),
        "height": round(shape.height.inches, 2)
    }
    if shape.has_text_frame:
        res["text_preview"] = shape.text[:30].replace('\n', ' ')
        para = shape.text_frame.paragraphs[0]
        if para.runs:
            run = para.runs[0]
            res["font_size"] = run.font.size.pt if run.font.size else "Auto"
            res["font_name"] = run.font.name
            if run.font.color and run.font.color.rgb:
                res["color"] = str(run.font.color.rgb)
    
    if shape.shape_type == 1: # Rectangle
        try:
            res["fill"] = str(shape.fill.fore_color.rgb) if shape.fill.type == 1 else "None"
        except:
            res["fill"] = "Error"
            
    return res

for i, slide in enumerate(prs.slides[:5]): # Check first 5 slides
    print(f"=== SLIDE {i+1} ===")
    for shape in slide.shapes:
        info = analyze_shape(shape)
        print(info)
    print("\n")
