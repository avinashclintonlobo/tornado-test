## TORNADO TEST
This is a sample project to test the Tornado server functionality using following sample app:
* MY-APP - a REST API based simple web service that allows us to compute factorial, square and cube values for a 
given input number.

License Information
-------------
All rights reserved.

Contributors
-------------
* Avinash Clinton Lobo

-------------

### Steps for computing data via MY-APP

#### Install the required packages
```
python -m pip install --no-deps -r requirements.txt
```

#### Start the MY-APP web service
```
Syntax:
    python -m my_app.web_service <port_number>
Eg:
    python -m my_app.web_service 8090
```

#### Submit a GET request to the MY-APP web service using single_get shell script in web_service_tester directory to check whether the web service is up and running or not.
```
Syntx:
    sh single_get.sh <port_number>
Eg:
    sh single_get.sh 8090
```

#### Submit a POST request to the MY-APP web service using single_post shell script in web_service_tester directory
```
Syntx:
    sh single_post.sh <port_number> <input_json_file_name> 
Eg:
    sh single_post.sh 8090 test_input.json
```

