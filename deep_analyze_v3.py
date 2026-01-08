import sys
from pptx import Presentation
from pptx.util import Inches

# Set encoding to avoid UnicodeEncodeError
sys.stdout.reconfigure(encoding='utf-8')

ppt_path = r'gui\PGDM_Training_FULL_FILL.pptx'

def analyze():
    try:
        prs = Presentation(ppt_path)
    except Exception as e:
        print(f"Error loading PPT: {e}")
        return

    print(f"REPORT_START")
    print(f"SlideCount: {len(prs.slides)}")
    
    for i in range(min(3, len(prs.slides))):
        slide = prs.slides[i]
        print(f"\nSLIDE_{i+1}")
        for shape in slide.shapes:
            try:
                name = shape.name
                left = round(shape.left.inches, 2)
                top = round(shape.top.inches, 2)
                width = round(shape.width.inches, 2)
                height = round(shape.height.inches, 2)
                text = ""
                font_name = "None"
                font_size = "None"
                font_color = "None"
                
                if shape.has_text_frame:
                    text = shape.text[:50].strip().replace('\n', ' ')
                    if shape.text_frame.paragraphs and shape.text_frame.paragraphs[0].runs:
                        run = shape.text_frame.paragraphs[0].runs[0]
                        font_name = run.font.name
                        font_size = run.font.size.pt if run.font.size else "Auto"
                        if run.font.color and run.font.color.rgb:
                            font_color = str(run.font.color.rgb)
                
                # Check for fill color (rectangles etc)
                fill_color = "None"
                try:
                    if shape.fill.type == 1:
                        fill_color = str(shape.fill.fore_color.rgb)
                except:
                    pass
                
                print(f"SHAPE|{name}|{shape.shape_type}|{left}|{top}|{width}|{height}|{font_name}|{font_size}|{font_color}|{fill_color}|{text}")
            except Exception as e:
                print(f"SHAPE_ERR|{e}")
    print(f"REPORT_END")

if __name__ == "__main__":
    analyze()
