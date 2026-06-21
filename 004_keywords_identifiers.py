# Keywords are reserved words in Python that have special meaning and ****************


# cannot be used as identifiers (names for variables, functions, classes, etc.). 
# Here are some examples of keywords in Python: 
# and, as, assert, break, class, continue, def, del, elif, else,
#  except, False, finally, for, from, global, if, import, in, is, 
# lambda, None, nonlocal, not, or, pass, raise, return, True, try,
#  while, with, yield

# python has 35 keywords in total (as of Python 3.10). You can get the list of keywords using the keyword module:
import keyword  
print(keyword.kwlist)

# Identifiers are names used to identify variables, functions, classes, and other objects in Python.
# They must follow certain rules:
# 1. An identifier must start with a letter (a-z, A-Z) or an underscore (_).
# 2. The rest of the identifier can contain letters, digits (0-9), and underscores.
# 3. Identifiers are case-sensitive (e.g., myVar and myvar are    different).
# 4. Identifiers cannot be the same as keywords.       
