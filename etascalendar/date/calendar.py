#!/usr/bin/env python3
# -*- coding:utf-8 -*-
###
# Created Date: Wednesday, September 8th 2021, 11:22:09 am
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

import logging
from date_utils import dateUtils

logging.basicConfig(format='[%(asctime)s][%(levelname)s] %(message)s', level=logging.INFO)

class calendar ():
    MONTHNAMES = [None, "Jan", "Feb", "Mar", "Apr", "May", "Jun",
                            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    DAYNAMES = [None, "Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

    def __init__(self, year):
        self.utils = date_utils.dateUtils ()
        self.year = year

    def create_month (self, month):
        """month -> A list of strings to fill the monthly table with

        The list contains entries for the week numbers and the 
        weekdays for the whole month and is produced as follows:
        [Wk#, Mo, Tu, We, Th, Fr, Sa, Su, Wk#, Mo, Tue, ...]
        """

        days_in_month = self.utils.days_in_month (self.year, month)

        #Get the week nmber of the first week and
        #which day of the week is first day of this month
        week_number, first_weekday = self.utils.week_data (self.year, month)

        ### Add First Week number and the pre-padding
        month_list = []
        month_list.append ("Wk" +str(week_number))
        month_list.extend ((first_weekday - 1) * [""])

        
        day=1
        while day <= days_in_month:
            if (day+first_weekday-1) % 7 == 1:
                #Triggers if the day is Monday
                week_number += 1
                month_list.append ("Wk" +str (week_number))
            month_list.append (day)
            day += 1

        #post-padding with blanks to ensure each table row would be the  same size
        month_list.extend ((8 - len (month_list) % 8) * [""])

        logging.debug (month_list)
        
        ret = {'days': month_list, 'month_name': self.MONTHNAMES [month]}
        return  (ret)