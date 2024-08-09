from setuptools import setup, find_packages

setup(
    name='processors-rst',
    version='0.0.2',
    long_description=open('README.md').read(),
    package_dir={"processors_rst": "src"},
    extras_require={
        "dev": ["twine>=4.0.2"],
    },
)