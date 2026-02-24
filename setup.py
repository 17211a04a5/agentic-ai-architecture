from setuptools import setup, find_packages

setup(
    name='agentic_ai_architecture',
    version='0.1.0',
    packages=find_packages(),
    install_requires=[
        'langchain',
        'openai',
        'pydantic',
        'python-dotenv',
        'chromadb',
        'faiss-cpu',
    ],
    author='Azax',
    author_email='azax@example.com',
    description='A comprehensive and modular architecture for building advanced agentic AI systems.',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/Azax/agentic-ai-architecture',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
        'Intended Audience :: Developers',
        'Intended Audience :: Science/Research',
        'Topic :: Scientific/Engineering :: Artificial Intelligence',
    ],
    python_requires='>=3.9',
)
