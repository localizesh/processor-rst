from setuptools import setup
import os

setup(
    name='processors-rst',
    version=os.environ.get('VERSION'),
    description="processors-rst",
    long_description=open('README.md').read(),
    package_dir={"processor_rst": "src"},
)
