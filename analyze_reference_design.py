"""
Analyze the reference PPT to extract design standards
"""
from pptx import Presentation
from pptx.util import Pt, Inches
from pptx.dml.color import RGBColor
from pathlib import Path
import json

def analyze_reference_ppt(file_path):
    """Analyze reference PPT for design standards"""
    prs = Presentation(file_path)
    
    analysis = {
        'slide_count': len(prs.slides),
        'dimensions': {
            'width': prs.slide_width.inches,
            'height': prs.slide_height.inches
        },
        'slides': []
    }
    
    for idx, slide in enumerate(prs.slides):
        slide_info = {
            'index': idx + 1,
            'layout_name': slide.slide_layout.name if hasattr(slide, 'slide_layout') else 'Unknown',
            'shapes': [],
            'background': None,
            'colors': []
        }
        
        # Analyze background
        if slide.background.fill.type:
            slide_info['background'] = str(slide.background.fill.type)
        
        # Analyze shapes
        for shape in slide.shapes:
            shape_data = {
                'type': shape.shape_type.name if hasattr(shape.shape_type, 'name') else str(shape.shape_type),
                'name': shape.name,
                'left': shape.left.inches,
                'top': shape.top.inches,
                'width': shape.width.inches,
                'height': shape.height.inches
            }
            
            # Text formatting
            if shape.has_text_frame:
                shape_data['has_text'] = True
                shape_data['text_preview'] = shape.text[:50] if shape.text else ''
                
                # Font details
                if shape.text_frame.paragraphs:
                    para = shape.text_frame.paragraphs[0]
                    if para.runs:
                        run = para.runs[0]
                        if run.font.size:
                            shape_data['font_size'] = run.font.size.pt
                        if run.font.name:
                            shape_data['font_name'] = run.font.name
                        if run.font.color and run.font.color.type:
                            try:
                                if hasattr(run.font.color, 'rgb'):
                                    rgb = run.font.color.rgb
                                    shape_data['font_color'] = f"RGB({rgb[0]}, {rgb[1]}, {rgb[2]})"
                            except:
                                pass
            
            # Fill color
            if shape.fill.type:
                shape_data['fill_type'] = str(shape.fill.type)
                try:
                    if hasattr(shape.fill, 'fore_color') and hasattr(shape.fill.fore_color, 'rgb'):
                        rgb = shape.fill.fore_color.rgb
                        shape_data['fill_color'] = f"RGB({rgb[0]}, {rgb[1]}, {rgb[2]})"
                        slide_info['colors'].append(shape_data['fill_color'])
                except:
                    pass
            
            slide_info['shapes'].append(shape_data)
        
        analysis['slides'].append(slide_info)
    
    return analysis

if __name__ == '__main__':
    ref_file = 'gui/PGDM_Training_FULL_FILL.pptx'
    
    print("🔍 Analyzing Reference PPT...")
    print("=" * 60)
    
    analysis = analyze_reference_ppt(ref_file)
    
    print(f"\n📊 Overall Statistics:")
    print(f"  Total Slides: {analysis['slide_count']}")
    print(f"  Dimensions: {analysis['dimensions']['width']}\" x {analysis['dimensions']['height']}\"")
    
    print(f"\n📄 Slide-by-Slide Analysis:")
    print("=" * 60)
    
    for slide in analysis['slides'][:5]:  # First 5 slides
        print(f"\nSlide {slide['index']}: {slide['layout_name']}")
        print(f"  Shapes: {len(slide['shapes'])}")
        print(f"  Background: {slide['background']}")
        
        # Show key shapes
        for shape in slide['shapes'][:3]:  # First 3 shapes per slide
            print(f"    - {shape['type']}: {shape.get('text_preview', 'No text')}")
            if 'font_size' in shape:
                print(f"      Font: {shape.get('font_name', 'Unknown')} {shape['font_size']}pt")
            if 'fill_color' in shape:
                print(f"      Fill: {shape['fill_color']}")
    
    # Save detailed analysis
    output_file = 'reference_ppt_analysis.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(analysis, f, indent=2, ensure_ascii=False)
    
    print(f"\n✅ Detailed analysis saved to: {output_file}")
    
    # Extract design patterns
    print(f"\n🎨 Design Patterns Detected:")
    print("=" * 60)
    
    all_colors = []
    all_fonts = set()
    all_font_sizes = set()
    
    for slide in analysis['slides']:
        all_colors.extend(slide['colors'])
        for shape in slide['shapes']:
            if 'font_name' in shape:
                all_fonts.add(shape['font_name'])
            if 'font_size' in shape:
                all_font_sizes.add(shape['font_size'])
    
    print(f"\n  Fonts Used: {', '.join(sorted(all_fonts))}")
    print(f"  Font Sizes: {', '.join(map(str, sorted(all_font_sizes)))}pt")
    print(f"  Unique Colors: {len(set(all_colors))}")
    
    # Most common colors
    from collections import Counter
    color_counts = Counter(all_colors)
    print(f"\n  Top 5 Colors:")
    for color, count in color_counts.most_common(5):
        print(f"    {color}: {count} uses")
