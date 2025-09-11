from setuptools import setup, find_packages

setup(
    name="pdf-ai-analyzer",
    version="1.0.0",
    description="A complete PDF text extraction and AI analysis tool",
    author="Your Name",
    packages=find_packages(),
    install_requires=[
        "openai>=1.0.0",
        "python-dotenv>=1.0.0",
        "PyPDF2>=3.0.0",
    ],
    python_requires=">=3.7",
    entry_points={
        'console_scripts': [
            'pdf-ai-analyzer=main:main',
        ],
    },
)