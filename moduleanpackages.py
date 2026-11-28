import math  # import module use with prefix
print(math.sqrt(16))


from math import sqrt  # import name directly no prefix
print(sqrt(16))

import pandas as pd     #alias pd
pd.DataFrame()


from collectionss import defaultdict, Counter   #multiple names

# the import order conventions (PEP8)

#1. Standard library
import os
import re
from collections import Counter

#2. Third-party
import pandas as pd
import requests

#3. Local / your own code
from myproject.utils import clean_data

# alphabetical within each group . This iss what tools like isort enforce automatically.
# stdlib -> third-party -> local , alphabetized

