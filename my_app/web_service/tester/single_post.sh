#! /bin/bash

# CURL command to send POST request to Tornado web server over localhost on given port
# $1 corresponds to given port - should be same as the port on which FACT web service is running
# $2 corresponds to input JSON file name
curl -v --insecure -X POST -d @$2 http://localhost:$1/my_app/ --header "Content-Type:application/json"
