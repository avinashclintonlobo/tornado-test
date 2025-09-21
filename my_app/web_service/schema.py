"""
@author: Avinash Clinton Lobo
"""

import json
import jsonschema
from tornado import gen
from tornado.concurrent import Future
from tornado_json.utils import container
from functools import wraps


def validate(input_schema=None):
    @container
    def _validate(rh_method):
        @wraps(rh_method)
        @gen.coroutine
        def _wrapper(self, *args, **kwargs):
            if input_schema is not None:
                try:
                    encoding = "UTF-8"
                    input_ = json.loads(self.request.body.decode(encoding))
                except ValueError:
                    raise jsonschema.ValidationError("Input is malformed... Could not decode JSON object!!!")
            else:
                input_ = None

            setattr(self, "body", input_)

            # Call the request-handler method
            output = rh_method(self, *args, **kwargs)

            if isinstance(output, Future):
                output = yield output

            self.success(output)

        setattr(_wrapper, "input_schema", input_schema)

        return _wrapper

    return _validate
