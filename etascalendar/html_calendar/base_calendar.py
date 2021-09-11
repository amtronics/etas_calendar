#!/usr/bin/env python3
# -*- coding:utf-8 -*-
###
# Created Date: Wednesday, September 8th 2021, 11:22:09 am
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

import logging
from etascalendar.html_calendar.date_utils import dateUtils
from itertools import repeat

#MUST RETURN STARTING WEEK NUMBER

class baseCalendar (object):
    """
    Base calendar class. 
    """
    January = 1

    def __init__(self) -> None:
        self.__utils = dateUtils ()


    def _monthdays(self, year, month):
        """
        year, month -> iterator for one month yielding day numbers. 
        For days outside the specified month the day number is -1; 
        """
        day1, ndays = self.__utils.monthrange(year, month)
        days_before = day1 % 7
        yield from repeat(-1, days_before)
        yield from range(1, ndays + 1)
        days_after = (- day1 - ndays) % 7
        yield from repeat(-1, days_after)


    def _monthdayscalendar(self, year, month):
        """
        year, month -> A matrix (list of lists) representing a month's calendar.
        Each row represents a week; days outside this month are -1.
        """
        days = list(self._monthdays(year, month))
        return [ days[i:i+7] for i in range(0, len(days), 7) ]


    def _yeardayscalendar(self, year):
        """
        year -> A matrix (3D list of list of lists)  representing a year's calendar
        """
        months = [
            self._monthdayscalendar(year, i)
            for i in range(self.January, self.January+12)
        ]
        return (months)
    
    def _first_week_number (self, year):
        return (self.__utils.initial_week_number (year))

