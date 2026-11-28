from setuptools import setup, find_packages

setup(
    name="json-config-loader-sdk",
    version="1.0.0",
    packages=find_packages(),
    description="A lightweight, zero-dependency Python library for loading, validating, and managing hierarchical JSON configuration files with environment variable overrides.",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    author="Gemini-Free Box",
    python_requires=">=3.8",
)
