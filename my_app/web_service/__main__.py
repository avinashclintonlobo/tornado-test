"""
@author: Avinash Clinton Lobo
"""

import sys
import json
import yaml
import logging.config
import logging.handlers
import tornado.ioloop
import tornado.web
import concurrent.futures
from abc import ABC
from tornado import gen
from tornado_json.requesthandlers import APIHandler
from tornado_json.application import Application
from tornado.options import define, options
import schema
from web_consumer import WebConsumer


# Defining default arguments
define("port", default=(len(sys.argv) > 1 and str(sys.argv[1]) or 80), help="Run on the given port")

# Defining base directory for web service
base_dir = "./my_app/web_service/"

# Start the logs configured by the following file
logging.config.dictConfig(yaml.load(open(base_dir + "logging_config.yml", "r"), Loader=yaml.Loader))

# Initializing object for orchestrator class
web_consumer = WebConsumer()


class MyAppAPI(APIHandler, ABC):
    # Creating a thread
    thread_pool = concurrent.futures.ThreadPoolExecutor(1)

    # Reading input schema
    with open(base_dir + "input_schema.json") as schema_file:
        schema_input = json.load(schema_file)


    @schema.validate(input_schema=schema_input)
    @gen.coroutine
    def post(self):
        data = json.loads(self.request.body.decode())
        results = yield self.thread_pool.submit(web_consumer.compute, data)
        return results


    @staticmethod
    def get():
        return None


def main():
    tornado.options.parse_command_line()

    # Define valid routes
    routes = [
        ("/my_app/?", MyAppAPI)
    ]

    # Create the tornado json based application
    app = Application(routes=routes, settings={})

    # Create the HTTP server
    http_server = tornado.httpserver.HTTPServer(app)

    # Listen on given port or on default HTTP port 80
    http_server.listen(options.port)

    # Start the HTTP server
    tornado.ioloop.IOLoop.instance().start()


if __name__ == "__main__":
    main()
