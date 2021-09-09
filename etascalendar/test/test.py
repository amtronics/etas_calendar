#!/usr/bin/env python3
# -*- coding:utf-8 -*-
###
# Created Date: Thursday, September 9th 2021, 9:54:32 am
# Author: Amin Gholamzadeh
# -----
# Last Modified: Thu Sep 09 2021
# Modified By: Amin Gholamzadeh
# -----
# Copyright (c) 2021 @amtronics
# 
# -----
# HISTORY:
# Date      	By	Comments
# ----------	---	----------------------------------------------------------
###

import calendar
from time import sleep
import datetime

c = calendar.HTMLCalendar ()
ret = c.formatyear (2021,1)
#print (ret)

c = calendar.Calendar ()
ret= c.monthdays2calendar (2021, 1)
print (ret)