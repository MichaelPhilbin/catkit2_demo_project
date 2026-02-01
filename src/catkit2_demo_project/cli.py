'''
The control software for an example testbed called catkit2_demo_project.

Usage:
  catkit2_demo_project start server [--port PORT_ID] [--simulated] [--config_path PATH]...
  catkit2_demo_project (-h | --help)
  catkit2_demo_project --version
  
Options:
  -p, --port PORT_ID      The port number on which the testbed server operates.
                          Defaults to the port specified in the config file.
  --simulated             Whether the testbed server should be run in simulated mode or not.
  -c, --config_path PATH  A path were additional config files can be found. By default,
                          the config directory of this example is prepended.
  -h, --help              Show this help message and exit.
  --version               Show version and exit.
'''

from catkit2.testbed.testbed import Testbed
from docopt import docopt
from . import config

from catkit2_demo_project import utils

def get_port(arguments, config):
    if arguments['--port'] is None:
        # Load port from config file.
        return config['testbed']['default_port']
    else:
        # Return specified port.
        try:
            return int(arguments['--port'])
        except ValueError:
            raise RuntimeError(
                'The supplied port number must be an integer.')


def main():
    arguments = docopt(__doc__, version='0.1')

    if arguments['start']:
        configuration = config.read_config(arguments['--config_path'])
        port = get_port(arguments, configuration)

        if arguments['server']:
            print(
                'Starting the catkit2_demo_project testbed on {}...'.format(
                    port))
            server = Testbed(port, arguments['--simulated'], configuration)

            print(
                'Use Ctrl-C to terminate the server and close all modules.')
            server.run()
