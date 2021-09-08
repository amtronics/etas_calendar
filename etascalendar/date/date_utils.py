#!/usr/bin/env python3
# -*- coding:utf-8 -*-
###
# Created Date: Wednesday, September 8th 2021, 4:57:28 pm
# Author: Amin Gholamzadeh
# -----
# Last Modified: Wed Sep 08 2021
# Modified By: Amin Gholamzadeh
# -----
# Copyright (c) 2021 @amtronics
# 
# -----
# HISTORY:
# Date      	By	Comments
# ----------	---	----------------------------------------------------------
###

class dateUtils ():
    '''
    Utility functions, adapted from Python's Demo/classes/Dates.py, which
    also assumes the current Gregorian calendar indefinitely extended in
    both directions. The code here calls January 1 of year 1 day number 1. 
    '''

    def __init__(self):
        ### create the constants ###
        # -1 is a placeholder for indexing purposes.
        self._DAYS_IN_MONTH = [-1, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        self._DAYS_BEFORE_MONTH = [-1]  # -1 is a placeholder for indexing purposes.
        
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

    def _total_day_count (self, year, month, day):
        "year, month, day -> ordinal day, considering 01-Jan-0001 as day 1."
        assert 1 <= month <= 12, 'month must be in 1..12'
        dim = self.days_in_month(year, month)
        assert 1 <= day <= dim, ('day must be in 1..%d for the year' % dim)
        return (self._days_before_year(year) +
                self._days_before_month(year, month) +
                day)

    def _isoweek1monday(self, year):
        "year -> returns the day number of the Monday starting week 1"
        THURSDAY = 3
        firstday = self._total_day_count(year, 1, 1)
        firstweekday = (firstday + 6) % 7  # See weekday() 
        week1monday = firstday - firstweekday
        if firstweekday > THURSDAY:
            week1monday += 7
        return week1monday
        
    def days_in_month(self, year, month):
        "year, month -> number of days in that month in that year."
        assert 1 <= month <= 12, month
        if month == 2 and self._is_leap(year):
            return 29
        return self._DAYS_IN_MONTH[month]

    def week_data (self, year, month, day=1):
        """year, month, day -> Returns tuple containing week number and week day

        The first ISO week of the year is the (Mon-Sun) week
        containing the year's first Thursday; 
        """

        week1monday = self._isoweek1monday(year)
        today = self._total_day_count(year, month, day)

        # Internally, week and day have origin 0
        week, day = divmod(today - week1monday, 7)
        if week >= 52:
            if today >= self._isoweek1monday(year+1):
                week = 0

        return (week+1, day+1)