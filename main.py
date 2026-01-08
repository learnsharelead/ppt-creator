"""
AI-Powered PowerPoint Generator
Main entry point for the application
"""
import sys
import os
from pathlib import Path

# Add the project root to the path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))


def main():
    """Main entry point for the application"""
    print("🎨 Starting AI PowerPoint Generator...")
    print("=" * 50)
    
    try:
        # Import and run the GUI
        from gui.main_window import PPTGeneratorApp
        
        app = PPTGeneratorApp()
        app.mainloop()
        
    except ImportError as e:
        print(f"\n❌ Import Error: {e}")
        print("\nPlease install the required dependencies:")
        print("  pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


def cli():
    """Command-line interface for quick generation"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="AI-Powered PowerPoint Generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --topic "Machine Learning Basics" --slides 10
  python main.py --topic "Q4 Sales Report" --style business --emoji minimal
  python main.py --gui  # Launch GUI mode
        """
    )
    
    parser.add_argument('--gui', action='store_true', help='Launch GUI mode')
    parser.add_argument('--topic', '-t', type=str, help='Presentation topic')
    parser.add_argument('--slides', '-n', type=int, default=10, help='Number of slides (5-25)')
    parser.add_argument('--style', '-s', type=str, default='professional',
                       choices=['professional', 'creative', 'academic', 'business', 'minimalist', 'tech', 'vibrant', 'dark'],
                       help='Presentation style')
    parser.add_argument('--emoji', '-e', type=str, default='moderate',
                       choices=['none', 'minimal', 'moderate', 'abundant'],
                       help='Emoji intensity')
    parser.add_argument('--output', '-o', type=str, help='Output file path')
    parser.add_argument('--api-key', type=str, help='Google Gemini API key')
    
    args = parser.parse_args()
    
    if args.gui or not args.topic:
        main()
        return
    
    # CLI mode
    print("🎨 AI PowerPoint Generator - CLI Mode")
    print("=" * 50)
    print(f"📋 Topic: {args.topic}")
    print(f"📊 Slides: {args.slides}")
    print(f"🎯 Style: {args.style}")
    print(f"😊 Emoji: {args.emoji}")
    print()
    
    # Set API key
    api_key = args.api_key or os.getenv('GOOGLE_API_KEY') or os.getenv('GEMINI_API_KEY')
    if not api_key:
        print("❌ Error: API key required. Set GOOGLE_API_KEY environment variable or use --api-key")
        sys.exit(1)
    
    try:
        from core.gemini_client import GeminiClient
        from core.ppt_generator import PPTGenerator
        
        print("🔄 Initializing AI...")
        client = GeminiClient(api_key)
        generator = PPTGenerator()
        
        emoji_map = {'none': 0, 'minimal': 1, 'moderate': 2, 'abundant': 3}
        
        print("🧠 Generating content with AI...")
        structure = client.generate_presentation(
            topic=args.topic,
            style=args.style,
            num_slides=args.slides,
            emoji_level=args.emoji
        )
        
        print("📝 Creating PowerPoint file...")
        output_path = generator.create_presentation(
            structure,
            color_scheme='corporate_blue',
            emoji_intensity=emoji_map.get(args.emoji, 2),
            output_path=args.output
        )
        
        print()
        print("✅ Presentation created successfully!")
        print(f"📁 Saved to: {output_path}")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        cli()
    else:
        main()
