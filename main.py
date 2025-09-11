import os
import sys
from pdf_extractor import PDFExtractor
from ai_analyzer import AIAnalyzer


class PDFAIApp:
    """Main application class"""

    def __init__(self):
        self.pdf_extractor = PDFExtractor()
        try:
            self.ai_analyzer = AIAnalyzer()
        except ValueError as e:
            print(f"Error initializing AI analyzer: {e}")
            sys.exit(1)

    def display_menu(self):
        """Display main menu"""
        print("\n" + "=" * 50)
        print("         PDF AI ANALYZER")
        print("=" * 50)
        print("1. Analyze PDF with custom question")
        print("2. Summarize PDF content")
        print("3. Get PDF information")
        print("4. Exit")
        print("-" * 50)

    def get_pdf_path(self) -> str:
        """Get PDF file path from user"""
        while True:
            pdf_path = input("Enter the path to your PDF file: ").strip()

            if not pdf_path:
                print("Please enter a valid path.")
                continue

            if not os.path.exists(pdf_path):
                print(f"File '{pdf_path}' not found. Please check the path.")
                continue

            if not pdf_path.lower().endswith('.pdf'):
                print("Please select a PDF file.")
                continue

            return pdf_path

    def analyze_pdf_with_question(self):
        """Analyze PDF with custom question"""
        print("\n--- PDF Analysis with Custom Question ---")

        pdf_path = self.get_pdf_path()

        # Extract text
        print("Extracting text from PDF...")
        text = self.pdf_extractor.extract_text_from_pdf(pdf_path)

        if not text:
            print("Failed to extract text from PDF.")
            return

        print(f"Successfully extracted {len(text)} characters of text.")

        # Get question from user
        question = input("\nEnter your question about the PDF content: ").strip()

        if not question:
            print("No question provided.")
            return

        # Analyze with AI
        print("\nAnalyzing with AI...")
        response = self.ai_analyzer.analyze_text(text, question)

        if response:
            print("\n" + "=" * 60)
            print("AI ANALYSIS RESULT:")
            print("=" * 60)
            print(response)
        else:
            print("Failed to get AI analysis.")

    def summarize_pdf(self):
        """Summarize PDF content"""
        print("\n--- PDF Summary ---")

        pdf_path = self.get_pdf_path()

        # Extract text
        print("Extracting text from PDF...")
        text = self.pdf_extractor.extract_text_from_pdf(pdf_path)

        if not text:
            print("Failed to extract text from PDF.")
            return

        print(f"Successfully extracted {len(text)} characters of text.")

        # Choose summary length
        print("\nChoose summary length:")
        print("1. Short (2-3 sentences)")
        print("2. Medium (1-2 paragraphs)")
        print("3. Long (detailed)")

        choice = input("Enter choice (1-3): ").strip()
        length_map = {"1": "short", "2": "medium", "3": "long"}
        length = length_map.get(choice, "medium")

        # Generate summary
        print(f"\nGenerating {length} summary...")
        summary = self.ai_analyzer.summarize_text(text, length)

        if summary:
            print("\n" + "=" * 60)
            print("PDF SUMMARY:")
            print("=" * 60)
            print(summary)
        else:
            print("Failed to generate summary.")

    def show_pdf_info(self):
        """Show PDF information"""
        print("\n--- PDF Information ---")

        pdf_path = self.get_pdf_path()

        # Get PDF info
        info = self.pdf_extractor.get_pdf_info(pdf_path)

        if info:
            print("\n" + "=" * 40)
            print("PDF INFORMATION:")
            print("=" * 40)
            for key, value in info.items():
                print(f"{key.replace('_', ' ').title()}: {value}")
        else:
            print("Failed to get PDF information.")

    def run(self):
        """Main application loop"""
        print("Welcome to PDF AI Analyzer!")
        print("Make sure you have set your OpenAI API key in the .env file.")

        while True:
            self.display_menu()

            choice = input("Enter your choice (1-4): ").strip()

            if choice == "1":
                self.analyze_pdf_with_question()
            elif choice == "2":
                self.summarize_pdf()
            elif choice == "3":
                self.show_pdf_info()
            elif choice == "4":
                print("Thank you for using PDF AI Analyzer!")
                break
            else:
                print("Invalid choice. Please try again.")

            input("\nPress Enter to continue...")


def main():
    """Entry point"""
    app = PDFAIApp()
    app.run()


if __name__ == "__main__":
    main()