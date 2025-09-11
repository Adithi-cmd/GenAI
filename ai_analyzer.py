from openai import OpenAI
from dotenv import load_dotenv
import os
from typing import Optional


class AIAnalyzer:
    """Handles AI-powered text analysis using OpenAI"""

    def __init__(self):
        # Load environment variables
        load_dotenv()

        # Get API key
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key not found. Please set OPENAI_API_KEY in .env file")

        # Initialize OpenAI client
        self.client = OpenAI(api_key=self.api_key)

    def analyze_text(self, text: str, question: str, max_tokens: int = 1500) -> Optional[str]:
        """
        Analyze text using OpenAI API

        Args:
            text (str): The text to analyze
            question (str): The question/prompt for analysis
            max_tokens (int): Maximum tokens for response

        Returns:
            Optional[str]: AI response or None if failed
        """
        try:
            # Create a comprehensive prompt
            prompt = f"""
            Please analyze the following text and answer the question: {question}

            Text to analyze:
            {text}

            Please provide a detailed and accurate response based on the content above.
            """

            # Make API call
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=max_tokens,
                temperature=0.7
            )

            return response.choices[0].message.content

        except Exception as e:
            print(f"Error analyzing text with AI: {e}")
            return None

    def summarize_text(self, text: str, length: str = "medium") -> Optional[str]:
        """
        Summarize text

        Args:
            text (str): Text to summarize
            length (str): Summary length - "short", "medium", "long"

        Returns:
            Optional[str]: Summary or None if failed
        """
        length_instructions = {
            "short": "Provide a brief summary in 2-3 sentences.",
            "medium": "Provide a comprehensive summary in 1-2 paragraphs.",
            "long": "Provide a detailed summary with key points and important details."
        }

        prompt = f"""
        {length_instructions.get(length, length_instructions["medium"])}

        Text to summarize:
        {text}
        """

        return self.analyze_text(text, prompt)