#!/usr/bin/env python3
# -*- coding:utf-8 -*-
###
# Created Date: Wednesday, September 8th 2021, 11:21:46 am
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

from etascalendar.html_calendar.base_calendar import baseCalendar

class HTMLCalendar (baseCalendar):
    '''
    Inherits from baseCalendar and implements formatting for HTML Calendar page
    '''
    MONTHNAMES = [-1, "Jan", "Feb", "Mar", "Apr", "May", "Jun",
                            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    DAYNAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    
    def __init__ (self, year):
        '''
        year number (int) -> None
        '''
        baseCalendar.__init__ (self)

        self.year = year
        self.calendar = self._yeardayscalendar (year)
        self.starting_week = self._first_week_number (year)

        
        #required for calculation of week numbers. This could have been achieved
        ##by storing week numbers for each week in the calendar argument but since
        #it's incremental, we can calculate it easily here
        self.__week_ptr = self.starting_week 

        #signals True when the month doesnt finish on Sunday and hence next month
        #starts with same week number
        self.__incomplete_week_f = False  


    def formatday(self, day):
        """
        Return a day as a table cell.
        """
        if day < 1 or day > 31:
            # day outside month
            self.__incomplete_week_f = True
            return '<td>&nbsp;</td>'
        else:
            self.__incomplete_week_f = False
            return '<td>%d</td>' % (day)

    def formatweeknumber (self, weeknumber):
        """
        Returns a week number as table cell
        """
        return '<td>Wk%d</td>' % (weeknumber)

    def formatweek(self, theweek):
        """
        Return a complete week as a table row.
        """

        s1 = self.formatweeknumber (self.__week_ptr) 
        s2 = ''.join(self.formatday(d) for d in theweek)

        if not self.__incomplete_week_f:
            self.__week_ptr += 1
            


        return '<tr>%s%s</tr>' % (s1, s2)

    def formatweekheader(self):
        """
        Return a header for a week as a table row.
        """
        s1 = '<td>&nbsp;</td>'
        s2 = ''.join ('<th>%s</th>' % (i) for i in self.DAYNAMES)
        return '<tr>%s%s</tr>' % (s1, s2)

    def formatmonthname(self, themonth):
        """
        Return a month name as a table row.
        """
        s = '%s %s' % (self.MONTHNAMES [themonth], self.year)
        return '<tr><th colspan="8">%s</th></tr>' % (s)


    def formatmonth(self, themonth):
        """
        Return a formatted month as a table.
        """       
        #macros for ease of use
        v = []
        A = v.append
        LF = A ('\n')
        
        A('<table border="1" cellpadding="1" cellspacing="1">');LF
        A(self.formatmonthname(themonth));LF
        A(self.formatweekheader());LF

        #internally everything is 0-indexed
        monthdayscalendar = self.calendar [themonth-1]
        for week in monthdayscalendar:
            A(self.formatweek(week)); LF

        A('</table>'); LF
        return ''.join(v)

    def formatyear(self):
        """
        Return a formatted year as a table of tables. All 12 months are under one column
        """
        v = []
        A = v.append
        LF = A ('\n')

        A('<table border="0" cellpadding="5" cellspacing="10"">');LF
        #A('<tr><th colspan="1">%s</th></tr>' % (self.year));LF

        for i in range(1, 13):
            # months in this row
            A('<tr>'); A('<td>')
            A(self.formatmonth(i))
            A('</td>'); A('</tr>');LF

        A('</table>')
        return ''.join(v)


class calendarPage ():
    '''
    Provides formatting for the HTML Page containing multiple yearly calendars
    '''
    def __init__(self):
        self._header = [] 
        self._body = []
        self._add_header ()

    def _add_header (self):
        """
        Add HTML page Headers. 
        TODO: Check all the header tags are fit for purpose and have functional relevance
        """
        A = self._header.append
        
        A('<?xml version="1.0"?>\n')
        A('<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">\n')
        A('<html>\n')
        A('<head>\n')
        A('<meta http-equiv="Content-Type" content="text/html;" />\n')
        A('<title> ETAS Calendar Excersise</title>\n')
        A('</head>\n')
        
        #not strictly header but adding here for ease
        A('<body>\n') 
        A('<table>\n')

    def add_table (self, content) -> None:
        '''
        yearly calendar html code (content) -> None
        adds a column in the page, to the right of previous column for the previous year.
        NB: There's no hard-coded limit enforced by this class on number of yearly calendars in each page        
        '''
        self._body.append ('<td>%s</td>' % content)

    def get_html_page (self):
        '''
        returns the html code for the whole page containing multiple yearly calendars
        '''
        self._body.append ('</table>\n')
        self._body.append ('</body>\n')
        self._body.append ('</html>\n')

        page = self._header + self._body 
        return ''.join(page).encode('ascii', "xmlcharrefreplace")

