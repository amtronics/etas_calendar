#!/usr/bin/env python3
# -*- coding:utf-8 -*-
###
# Created Date: Wednesday, September 8th 2021, 4:57:28 pm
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

import logging

class dateUtils ():
    '''
    Utility functions, adapted from Python's Demo/classes/Dates.py, which
    also assumes the current Gregorian calendar indefinitely extended in
    both directions. The code here calls January 1 of year 1 day number 1. 
    '''
    MINYEAR = 1
    MAXYEAR = 9999
    February = 2

    def __init__(self):
        ### create the constants ###

        # -1 is a placeholder for indexing purposes.
        # Number of days per month (except for February in leap years)
        self._DAYS_IN_MONTH = [-1, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        self._DAYS_BEFORE_MONTH = [-1] 
        
        dbm = 0
        for dim in self._DAYS_IN_MONTH[1:]:
            self._DAYS_BEFORE_MONTH.append(dbm)
            dbm += dim


    def _is_leap(self, year):
        "year -> True if leap year, else False"

        ''' 
        1. If the year is evenly divisible by 4, go to step 2. Otherwise, go to step 5.
        2. If the year is evenly divisible by 100, go to step 3. Otherwise, go to step 4.
        3. If the year is evenly divisible by 400, go to step 4. Otherwise, go to step 5.
        4. The year is a leap year (it has 366 days).
        5. The year is not a leap year (it has 365 days).
        '''    
        is_leap = False
        if year % 4 == 0:   
            if year % 100 != 0: 
                is_leap = True
            elif year % 400 == 0:
                is_leap = True
        
        return is_leap

    def _days_before_year(self, year):
        "year -> number of days before January 1st of year."
        y = year - 1
        return y*365 + y//4 - y//100 + y//400

    def _days_before_month(self, year, month):
        "year, month -> number of days in year preceding first day of month."
        assert 1 <= month <= 12, 'month must be in 1..12'
        return self._DAYS_BEFORE_MONTH[month] + (month > 2 and self._is_leap(year))

    def _ord_day_count (self, year, month, day):
        "year, month, day -> ordinal day, considering 01-Jan-0001 as day 1."
        assert 1 <= month <= 12, 'month must be in 1..12'
        dim = self._days_in_month(year, month)
        assert 1 <= day <= dim, ('day must be in 1..%d for the year' % dim)
        return (self._days_before_year(year) +
                self._days_before_month(year, month) +
                day)

       
    def _days_in_month(self, year, month):
        "year, month -> number of days in that month in that year."
        assert 1 <= month <= 12, month
        if month == self.February and self._is_leap(year):
            return 29
        return self._DAYS_IN_MONTH[month]

    def _weekday(self, year, month, day):
        "year, month, day -> day of the week, where Monday == 0 ... Sunday == 6."
        
        if not self.MINYEAR <= year <= self.MAXYEAR:
            raise Exception ("Invalid Year")

        return (self._ord_day_count(year, month, day) + 6) % 7


    def monthrange(self, year, month):
        """year, month -> weekday for day1 (0-6 ~ Mon-Sun) and number of days (28-31)"""

        day1 = self._weekday(year, month, 1)
        ndays = self._days_in_month (year, month)
        return day1, ndays



    def initial_week_number(self,year):
        """ year -> starting week number for the year (0 or 1) 
        If Year starts after Thursday, starting week is #0, else it's #1
        """
        THURSDAY = 3
        firstday = self._ord_day_count(year, 1, 1)
        firstweekday = (firstday + 6) % 7  

        return int (not (firstweekday > THURSDAY))
        