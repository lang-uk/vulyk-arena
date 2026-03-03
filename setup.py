#!/usr/bin/env python
# -*- coding: utf-8 -*-
try:
    from setuptools import setup
except ImportError:
    from distutils.core import setup

with open("requirements.txt", "r", encoding="utf-8") as fd:
    requirements = list(filter(lambda r: not r.strip().startswith("#"), fd.readlines()))


setup(
    name="vulyk_arena",
    version="0.1.0",
    description="Vulyk pairwise translation comparison plugin",
    author="Dmytro Chaplynskyi",
    author_email="chaplinsky.dmitry@gmail.com",
    packages=[
        "vulyk_arena",
        "vulyk_arena.models",
        "vulyk_arena.static",
    ],
    package_dir={"vulyk_arena": "vulyk_arena"},
    include_package_data=True,
    install_requires=requirements,
    license="MIT",
    zip_safe=False,
    keywords="vulyk_arena",
    classifiers=[
        "Development Status :: 2 - Pre-Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Natural Language :: English",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
    ],
    scripts=[],
)
