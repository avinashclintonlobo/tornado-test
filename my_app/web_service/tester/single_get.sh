#! /bin/bash

# CURL command to send GET request to Tornado web server over localhost on given port
# $1 corresponds to given port - should be same as the port on which FACT web service is running
curl -v -X GET http://localhost:$1/my_app/
