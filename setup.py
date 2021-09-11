#!/usr/bin/env python3
# -*- coding:utf-8 -*-
###
# Created Date: Thursday, September 9th 2021, 11:12:48 am
# Author: Amin Gholamzadeh
# -----
# Last Modified: Sat Sep 11 2021
# Modified By: Amin Gholamzadeh
# -----
# Copyright (c) 2021 @amtronics
# 
# -----
# HISTORY:
# Date      	By	Comments
# ----------	---	----------------------------------------------------------
###
from setuptools import setup, find_packages
import platform

# build dependency list:
install_depends = []     # cross-platform packages


setup(
    name='etas-calendar',
    url='etascalendar',
    version='0.10',
    description='x',
    author="Amin Gholamzadeh",
    author_email="amin.gholamzadeh@icloud.com",
    platforms=["any"],
    classifiers=[
        "Development Status :: Beta",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering"
    ],
    packages=find_packages(exclude=['test', "tests"]),
    include_package_data=True,
    zip_safe=False,
    install_requires=install_depends,
    entry_points={
        'console_scripts': [
            'etascalendar_makeall = etascalendar.__main__:generate_all',
        ],
    }
)

# eof