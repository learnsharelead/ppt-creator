"""
Compare Enhanced PPT with Reference PPT
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pathlib import Path

def analyze_ppt(file_path, name):
    """Analyze a PPT file"""
    print(f"\n{'='*60}")
    print(f"📊 Analyzing: {name}")
    print(f"{'='*60}")
    
    prs = Presentation(file_path)
    print(f"Slide Size: {prs.slide_width.inches:.2f}\" x {prs.slide_height.inches:.2f}\"")
    print(f"Total Slides: {len(prs.slides)}")
    
    for idx, slide in enumerate(prs.slides):
        print(f"\n--- Slide {idx+1} ---")
        shapes_info = []
        
        for shape in slide.shapes:
            info = {
                'name': shape.name,
                'type': shape.shape_type,
                'left': round(shape.left.inches, 2),
                'top': round(shape.top.inches, 2),
                'width': round(shape.width.inches, 2),
                'height': round(shape.height.inches, 2),
            }
            
            # Get fill color
            try:
                if shape.fill and shape.fill.type == 1:  # Solid
                    rgb = shape.fill.fore_color.rgb
                    info['fill'] = f"RGB({rgb[0]},{rgb[1]},{rgb[2]})"
            except:
                pass
            
            # Get text
            if shape.has_text_frame:
                text = shape.text_frame.text.strip()[:50]
                info['text'] = text if text else "(empty)"
                
                # Font info
                try:
                    if shape.text_frame.paragraphs:
                        para = shape.text_frame.paragraphs[0]
                        if para.runs:
                            run = para.runs[0]
                            if run.font.size:
                                info['font_size'] = run.font.size.pt
                            if run.font.color and run.font.color.rgb:
                                rgb = run.font.color.rgb
                                info['font_color'] = f"RGB({rgb[0]},{rgb[1]},{rgb[2]})"
                except:
                    pass
            
            shapes_info.append(info)
        
        # Print shapes
        for s in shapes_info[:8]:  # First 8 shapes
            text_preview = s.get('text', '')[:30] if s.get('text') else ''
            fill = s.get('fill', 'None')
            font_size = s.get('font_size', 'N/A')
            font_color = s.get('font_color', 'N/A')
            
            print(f"  [{s['name'][:20]}] Pos:({s['left']},{s['top']}) Size:({s['width']},{s['height']})")
            if text_preview:
                print(f"      Text: \"{text_preview}...\" Font:{font_size}pt Color:{font_color}")
            if fill != 'None':
                print(f"      Fill: {fill}")

# Compare
print("🔍 COMPARISON: Enhanced vs Reference")
print("="*70)

enhanced = "gui/PGDM_Placement_Training_Plan_ABS_enhanced.pptx"
reference = "gui/PGDM_Training_FULL_FILL.pptx"

# Check if files exist
if not Path(enhanced).exists():
    print(f"❌ Enhanced file not found: {enhanced}")
else:
    analyze_ppt(enhanced, "ENHANCED (Your Output)")

if not Path(reference).exists():
    print(f"❌ Reference file not found: {reference}")
else:
    analyze_ppt(reference, "REFERENCE (Expected)")

# Print key differences
print("\n" + "="*70)
print("📋 KEY DESIGN SPECIFICATIONS FROM REFERENCE:")
print("="*70)
print("""
TITLE SLIDE (Slide 1):
  - Background: Picture + Dark overlay RGB(30,41,59)
  - Title: 60pt, White, Bold, Position: (0.8, 0.0)
  - Subtitle: 32pt, Cyan RGB(6,182,212), Position: (1.0, 3.47)
  - Tagline: 24pt, White, Position: (1.0, 6.33)

CONTENT SLIDES (Slides 2+):
  - Header Bar: RGB(99,102,241) indigo, Height: 1.2", Width: full
  - Header Title: 44pt, White, Bold, Position: (0.5, 0.3)
  - Content Card: Rounded Rectangle, White fill, Position: (1.0, 1.8), Size: (11.3, 5.0)
  - Icon Circle: 0.8" diameter, Colored, Position: (1.2, 2.0)
  - Section Title: 28pt, Colored (matches header), Bold
  - Bullet Text: 22pt, Dark RGB(30,41,59)
""")
