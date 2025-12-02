"""Module is like a code library which can be used to borrow the code written by somebody else in your python program. There two types of modules in python.1.Built in Modules:-These modules are ready to import and use in the python interpreter,there is no need to install the module explicitly.
2.External Module:-These modules are imported from the third party file or can be installed using package manager like pip or conda."""
#PIP COMMAND
"""It can be used as a package manager pip to install a python module.Example: pip install pandas """
import pandas as pd
print(pd.read_csv("example.csv"))