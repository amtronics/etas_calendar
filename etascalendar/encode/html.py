
class HTMLCalendar ():
    '''
    Generates HTML code for the calendar
    '''
    MONTHNAMES = [-1, "Jan", "Feb", "Mar", "Apr", "May", "Jun",
                            "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    DAYNAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    
    def __init__ (self, yeardayscalendar, starting_week, year, index=0):
        self.year = year
        self.calendar = yeardayscalendar
        self.index = 0
        self.starting_week = starting_week
        self.week_ptr = starting_week


    def formatday(self, day):
        """
        Return a day as a table cell.
        """
        if day < 1 or day > 31:
            # day outside month
            return '<td>&nbsp;</td>'
        else:
            return '<td>%d</td>' % (day)

    def formatweeknumber (self, weeknumber):
        """
        Returns a week number as table cell
        """
        return '<td>Wk%d</td>' % (weeknumber)

    def formatweek(self, theweek, weeknumber):
        """
        Return a complete week as a table row.
        """
        s1 = self.formatweeknumber (weeknumber) 
        s2 = ''.join(self.formatday(d) for d in theweek)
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
            A(self.formatweek(week, self.week_ptr)); LF
            self.week_ptr += 1

        A('</table>'); LF
        return ''.join(v)


    # def formatyear(self, theyear, width=3):
    #     """
    #     Return a formatted year as a table of tables.
    #     """
    #     v = []
    #     a = v.append
    #     width = max(width, 1)
    #     a('<table border="0" cellpadding="0" cellspacing="0" class="%s">' %
    #       self.cssclass_year)
    #     a('\n')
    #     a('<tr><th colspan="%d" class="%s">%s</th></tr>' % (
    #         width, self.cssclass_year_head, theyear))
    #     for i in range(January, January+12, width):
    #         # months in this row
    #         months = range(i, min(i+width, 13))
    #         a('<tr>')
    #         for m in months:
    #             a('<td>')
    #             a(self.formatmonth(theyear, m, withyear=False))
    #             a('</td>')
    #         a('</tr>')
    #     a('</table>')
    #     return ''.join(v)

    # def formatyearpage(self, theyear, width=3, css='calendar.css', encoding=None):
    #     """
    #     Return a formatted year as a complete HTML page.
    #     """
    #     if encoding is None:
    #         encoding = sys.getdefaultencoding()
    #     v = []
    #     a = v.append
    #     a('<?xml version="1.0" encoding="%s"?>\n' % encoding)
    #     a('<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">\n')
    #     a('<html>\n')
    #     a('<head>\n')
    #     a('<meta http-equiv="Content-Type" content="text/html; charset=%s" />\n' % encoding)
    #     if css is not None:
    #         a('<link rel="stylesheet" type="text/css" href="%s" />\n' % css)
    #     a('<title>Calendar for %d</title>\n' % theyear)
    #     a('</head>\n')
    #     a('<body>\n')
    #     a(self.formatyear(theyear, width))
    #     a('</body>\n')
    #     a('</html>\n')
    #     return ''.join(v).encode(encoding, "xmlcharrefreplace")

