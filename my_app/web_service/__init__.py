"""
@author: Avinash Clinton Lobo
"""

import sys
import os


# Adding system paths for imports
cwd = os.getcwd()
sys.path.append(os.path.abspath(cwd + "/my_app/"))
sys.path.append(os.path.abspath(cwd + "/my_app/web_service/"))
sys.path.append(os.path.abspath(cwd + "/my_app/app/"))
sys.path.append(os.path.abspath(cwd + "/my_app/app/fact_app/"))
sys.path.append(os.path.abspath(cwd + "/my_app/app/square_app/"))
sys.path.append(os.path.abspath(cwd + "/my_app/app/cube_app/"))
