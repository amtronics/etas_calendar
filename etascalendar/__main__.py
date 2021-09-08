# boilerplate for application startup:
import argparse, logging

# set up the log message format to give the date/time and the severity, as well as the actual message
logging.basicConfig(format='[%(asctime)s][%(levelname)s] %(message)s', level=logging.DEBUG)

def parseArgs():
  '''Sets up argument parser for command line arguments and generates help text for -h/--help args'''
  # configure parser
  parser = argparse.ArgumentParser(description='Application Title Here')
  parser.add_argument('--logging', metavar='logging-level', choices=['debug','info','warning','error','critical'], default='info', help='sets the logging level')
  # add more arguments here; lots of documentation and examples in the python lib documentation
  
  # actually parse the arguments
  args = parser.parse_args()
  
  # update logging configuration:
  logging.getLogger().setLevel( getattr( logging, args.logging.upper() ) )
  
  # dump arguments parsed, including default values
  logging.debug( 'parsed arguments: {}'.format( args ) )
  
  return args
  
def main():
  # parse arguments, then go off and do what we're here for:
  args = parseArgs()
  
  # stuff here
  
  # done:
  return

# put other functions/classes/whatevs here  

# catch handler for if we're invoked as 
#
#   python <script_name>.py
#
if __name__ == '__main__':
  main()

# eof
