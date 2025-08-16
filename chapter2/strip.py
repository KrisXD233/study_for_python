favourite_language = "python "
print(favourite_language,"1")
print(favourite_language.rstrip()+"1")#临时删空格

favourite_language = favourite_language.rstrip()#删掉这个变量中右边的空格
print(favourite_language+"1")

favourite_language = " python "
print(favourite_language)
print(favourite_language.rstrip())#删右边
print(favourite_language.lstrip())#删左边
print(favourite_language.strip())#全删了