# 1. Direct import
# import moduleName
import demo1
demo1.add(1,3)
demo1.greet()
print(demo1.var)

# 2. from module name import member
from demo1 import greet
greet()

# 3. from module name import members
from demo1 import greet, add, var
greet()
add(1,2)
print(var)

# 4. from moduleName import all
from demo1 import *
greet()
add(1,3)
print(var)

# 5. By alice name
import demo1 as d
d.add(1,5)
d.greet()
print(d.var)