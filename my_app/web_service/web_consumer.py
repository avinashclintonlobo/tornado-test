"""
@author: Avinash Clinton Lobo
"""

import time
import json
import logging
import functools
from my_app.app.fact_app.compute_factorial import ComputeFactorial
from my_app.app.square_app.compute_square import ComputeSquare
from my_app.app.cube_app.compute_cube import ComputeCube


class WebConsumer:
    def __init__(self):
        """
        Initializing web consumer
        """
        logging.info('Initializing & creating relevant objects for the web service')

        # Loading default values JSON
        with open('my_app/web_service/default_values.json') as json_file:
            self.default_values = json.load(json_file)

        # Initializing objects of Fact, Square and Cube classes
        self.fact_obj = ComputeFactorial()
        self.square_obj = ComputeSquare()
        self.cube_obj = ComputeCube()

        logging.info('================================')
        logging.info('All objects created successfully')
        logging.info('================================')


    def compute(self, data):
        """
        Orchestrator method to compute factorial, square and cube.

        Args:
            data: Input JSON payload

        Returns: Output JSON payload
        """
        # Fetching tracking ID from input payload for logging purposes - useful in case of multiple services
        unique_tracking_id = data.get('unique_tracking_id', 'XYZ1234')

        # Fetching batch ID from input payload for batch level logging
        batch_id = data.get('batch_id', '777')

        try:
            # Storing start time epoch for current request
            start_epoch = time.perf_counter()

            for trans in data['transaction_list']:
                try:
                    # Setting error flag as true initially
                    trans['error_flag'] = True

                    # Fetching input number from input payload
                    num = trans['input_number']

                    # Invoking factorial computation
                    try:
                        # Invoking get_factorial function to compute factorial value for a given input number
                        trans['fact'] = self.fact_obj.get_factorial(num)
                    except Exception as e:
                        # Logging exception details
                        logging.info('Error while computing factorial for a given number :: Unique Tracking ID -> '
                                     + unique_tracking_id + ' :: Batch ID -> ' + batch_id + ' :: Error Trace -> '
                                     + str(e), exc_info=True)
                        raise e

                    # Invoking square computation
                    try:
                        # Invoking get_square function to compute square value for a given input number
                        trans['square'] = self.square_obj.get_square(num)
                    except Exception as e:
                        # Logging exception details
                        logging.info('Error while computing square for a given number :: Unique Tracking ID -> '
                                     + unique_tracking_id + ' :: Batch ID -> ' + batch_id + ' :: Error Trace -> '
                                     + str(e), exc_info=True)
                        raise e

                    # Invoking cube computation
                    try:
                        # Invoking get_cube function to compute cube value for a given input number
                        trans['cube'] = self.cube_obj.get_cube(num)
                    except Exception as e:
                        # Logging exception details
                        logging.info('Error while computing cube for a given number :: Unique Tracking ID -> '
                                     + unique_tracking_id + ' :: Batch ID -> ' + batch_id + ' :: Error Trace -> '
                                     + str(e), exc_info=True)
                        raise e

                    # Setting error flag as False if everything goes fine
                    trans['error_flag'] = False
                except Exception as e:
                    logging.info('Error while computation in orchestrator :: Unique Tracking ID -> '
                                 + unique_tracking_id  + ' :: Batch ID -> ' + batch_id + ' :: Error Trace -> '
                                 + str(e), exc_info=True)

            # Checking failed transactions and adding default fields
            self.add_default_fields(data, level='transaction')

            # Storing end time epoch for current request
            end_epoch = time.perf_counter()

            # Computing processing time for current request
            overall_processing_time = round((end_epoch - start_epoch) * 1000, 2)

            # Logging processing time
            logging.info('Response Stats :: Unique Tracking ID -> ' + unique_tracking_id + ' ^~^ ' + 'Batch ID -> '
                         + batch_id + ' :: ' + 'Overall Processing Time -> ' + str(overall_processing_time) + 'ms')
        except Exception as e:
            logging.info('Error while computation in orchestrator :: Unique Tracking ID -> '
                         + unique_tracking_id + ' :: Batch ID -> ' + batch_id + ' :: Error Trace -> '
                         + str(e), exc_info=True)
            logging.info('Returning default values :: Unique Tracking ID -> ' + unique_tracking_id)
            self.add_default_fields(data, level='request')    # Fill default fields for entire batch
        return data


    @staticmethod
    def str_decorator(func):
        @functools.wraps(func)
        def wrapper(self, num):
            result = func(self, num)
            return str(result)
        return wrapper


    def add_default_fields(self, data, level):
        """
        Helper function to add default fields to data in case of any error/exception.

        Args:
            data: Input data
            level: Level in which processing failed - either at request level or transaction level

        Returns: None
        """
        for trans in data['transaction_list']:
            if level == 'transaction':
                if trans.get('error_flag', True):
                    for key, value in self.default_values.items():
                        trans[key] = value
            else:
                for key, value in self.default_values.items():
                    trans[key] = value
                    trans['error_flag'] = True
        return None
