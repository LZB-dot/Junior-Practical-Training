#   模块
#   模块的定义：一个.py文件
#   模块的作用：将函数分组，逻辑上将相关的函数放在一起，方便维护和使用

#   定义模块：编写一个.py文件

#   使用模块：
#   可以使用python自带的
import time
print(time.time())

#   可以使用自定义的模块
#   import t1               #有风险
#   import study.t2 as t
from study.python_base import t2 as t

t.sum(10,20,"+")

from study.python_base.t2 import sum
sum(10,20,"+")


#   可以使用第三方模块
#   第一步：安装第三方模块  pip install 模块名
#   第二步：导入第三方模块  import 模块名



