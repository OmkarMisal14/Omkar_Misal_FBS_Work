# 1.Direct import 
import packadges.module1
packadges.module1.demo1()
print(packadges.module1.m1)

# 2. Alice name import 
import packadges.module1 as m
m.demo1()
print(m.m1)

# 3. from packadgeName.module name import member
from packadges.module2 import demo2
demo2()

# 4. from packadgeName.module name import members
from packadges.module2 import demo2, m2
demo2()
print(m2)

# 5. from packdgeName.module import all
from packadges.module2 import *
demo2()
print(m2)