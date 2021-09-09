#!/usr/bin/env python3
# -*- coding:utf-8 -*-
###
# Created Date: Wednesday, September 8th 2021, 11:00:54 am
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


import argparse, logging
import etascalendar.html_calendar as html_calendar

# set up the log message format to give the date/time and the severity, as well as the actual message
logging.basicConfig(format='[%(asctime)s][%(levelname)s] %(message)s')


#validate filename input
def htmlfile(value):
    if not value.endswith('.html'):
        raise argparse.ArgumentTypeError(
            'argument filename must be of type *.html')
    return value

#validate year input
def validyear(value):
  try:
    year = int (value)
    if year < 1582:
      raise Exception
  
  except:
    raise argparse.ArgumentTypeError('argument year must be a valid number greater than 1582')
  else:
    return year


def parseArgs():
  '''Sets up argument parser for command line arguments and generates help text for -h/--help args'''
  # configure parser
  parser = argparse.ArgumentParser(description='ETAS Calendar')
  parser.add_argument('--logging', metavar='logging-level', choices=['debug','info','warning','error','critical'], default='info')
  parser.add_argument('filename', default='calendar.html', type=htmlfile)
  parser.add_argument('year', type=validyear)

  args = parser.parse_args()
  
  # update logging configuration:
  logging.getLogger().setLevel( getattr( logging, args.logging.upper() ) )
  
  # dump arguments parsed, including default values
  logging.debug( 'parsed arguments: {}'.format( args ) )
  
  return args

  
def main():
  # parse arguments, then go off and do what we're here for:
  args = parseArgs()
  
  #create one page object
  page = html_calendar.calendarPage ()
  
  #create as many yearly calendars are required. Here we only do year-1...year+1
  for year in range (args.year-1, args.year+2):
    cal = html_calendar.HTMLCalendar (year)
    content = cal.formatyear ()
    page.add_table (content)

    del cal


  content = page.get_html_page ()
  with open(args.filename,'wb') as f:
   f.write (content)




  # done:
  return




# catch handler for if we're invoked as 
# python <script_name>.py
if __name__ == '__main__':
  main()

# eof
