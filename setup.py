from setuptools import setup, find_packages

setup(
    name="playwright_project",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "pytest>=7.0.0",
        "pytest-playwright>=0.3.0",
        "pytest-html>=3.1.1",
        "pytest-reporter-html1>=0.9.0",
        "pytest-metadata>=2.0.0",
        "pytest-xdist>=3.0.0",
        "pytest-rerunfailures>=10.2"
    ]
)