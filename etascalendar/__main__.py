#!/usr/bin/env python3
# -*- coding:utf-8 -*-
###
# Created Date: Wednesday, September 8th 2021, 11:00:54 am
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


import argparse, logging
from typing import final
import etascalendar.html_calendar as html_calendar
import os
import sys

# set up the log message format to give the date/time and the severity, as well as the actual message
logging.basicConfig(format='[%(asctime)s][%(levelname)s] %(message)s')


def htmlfile(value):
    #validate filename input
    if not (value.endswith('.html') or (value.endswith('.htm'))):
        raise argparse.ArgumentTypeError(
            'filename must be of type *.html or *.htm')
    return value

def validyear(value):
  #validate year input
  try:
    year = int (value)
  except ValueError:
    raise argparse.ArgumentTypeError('year must be a valid number and greater than 1582')
  else:
    if year < 1582:
      raise argparse.ArgumentTypeError ("year should be greater than 1582")
    return year


def parseArgs():
  '''Sets up argument parser for command line arguments and generates help text for -h/--help args'''
  # configure parser
  parser = argparse.ArgumentParser(description='ETAS HTML Calendar')
  parser.add_argument('--logging', metavar='logging-level', choices=['debug','info','warning','error','critical'], default='info')
  parser.add_argument('filename', default='calendar.html', type=htmlfile)
  parser.add_argument('year', type=validyear)

  args = parser.parse_args()
  
  # update logging configuration:
  logging.getLogger().setLevel( getattr( logging, args.logging.upper() ) )
  
  # dump arguments parsed, including default values
  logging.debug( 'parsed arguments: {}'.format( args ) )
  
  return args

  
def make_page (filename, year):
  #create one page object
  page = html_calendar.calendarPage ()
  
  #create as many yearly calendars are required. Here we only do year-1...year+1
  for year in range (year-1, year+2):
    cal = html_calendar.HTMLCalendar (year)
    content = cal.formatyear ()
    page.add_table (content)
    
    logging.debug ('content for year {} has been created'.format (year))
    del cal

  #in case user has input a directory that doesnt exist
  try:
    os.makedirs (os.path.dirname (filename))
  except:
    pass

  content = page.get_html_page ()

  try:
    with open(filename,'wb') as f:
      f.write (content)    
  except:
    logging.exception ('Error occured on writing to file')
  else:
    logging.info ('HTML Page "{}" is Ready'.format (filename)) 




def main():
  # parse arguments, then go off and do what we're here for:
  
  args = None
  try:
    args = parseArgs()
  except:
    sys.exit (1)


  make_page (args.filename, args.year)
  sys.exit (0)
  

#this will be run from the generate_all_calendars script after package installation
def generate_all ():
  directory = r'calendar_outputs'
  years = [1800, 1900, 2000, 2017]

  #create one page object
  page = html_calendar.calendarPage ()
  
  for year in years:
    filename = os.path.join (directory, str(year) + '.html')
    make_page (filename, year)

  sys.exit (0)




# catch handler for if we're invoked as 
# python <script_name>.py
if __name__ == '__main__':
  main()

# eof
