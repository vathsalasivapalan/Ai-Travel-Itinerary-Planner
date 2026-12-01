# to make our modular logic into package 
from setuptools import setup , find_packages

with open("requirements.txt", encoding="utf-8") as f:
    requirements = [
        line.strip()
        for line in f
        if line.strip() and not line.startswith("#")
    ]

setup(
    name ="AI TRAVEL PLANNER AGENT",
    version = "0.2",
    author = "vathsala sivapalan",
    packages = find_packages(),
    install_requires= requirements,

)




